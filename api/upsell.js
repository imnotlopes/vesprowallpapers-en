// POST /api/upsell  { session_id: "cs_..." }  → upsell de 1 clique na página de obrigado.
// Cobra o MESMO cartão da compra (salvo pela Stripe com setup_future_usage), sem o cliente digitar nada.
// Se o banco pedir confirmação (3D Secure) ou recusar, devolve { redirect } para um checkout normal da Stripe
// já com o cliente preenchido (aí ele confirma lá). Nunca cobra duas vezes a mesma compra (chave de idempotência).
const { stripe, readRaw, siteDe, modoDemo, imagens } = require("./_stripe");
const { MOEDA, UPSELL, ORIGEM } = require("./_ofertas");

const ID_OK = /^cs_(test|live)_[A-Za-z0-9]+$/;

async function corpo(req) {
  if (req.body && typeof req.body === "object") return req.body;
  if (typeof req.body === "string") { try { return JSON.parse(req.body); } catch (e) { return {}; } }
  try { return JSON.parse((await readRaw(req)) || "{}"); } catch (e) { return {}; }
}

// Checkout normal da Stripe para o upsell (quando o 1 clique não dá)
async function checkoutReserva(site, s) {
  const nova = await stripe("POST", "/checkout/sessions", {
    mode: "payment",
    locale: "auto",
    customer: s.customer || undefined,
    customer_email: s.customer ? undefined : (s.customer_details && s.customer_details.email) || undefined,
    line_items: [{ quantity: 1, price_data: { currency: MOEDA, unit_amount: UPSELL.preco, product_data: { name: UPSELL.nome, description: UPSELL.desc, images: imagens(site, UPSELL.imagem) } } }],
    payment_intent_data: { description: UPSELL.nome, metadata: { origem: ORIGEM, tipo: "upsell-checkout", upsell_de: s.id } },
    success_url: `${site}/thank-you/?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${site}/thank-you/?session_id=${s.id}`,
    metadata: { origem: ORIGEM, plano: UPSELL.chave, upsell_de: s.id }
  });
  return nova.url;
}

module.exports = async (req, res) => {
  if (req.method !== "POST") return res.status(405).end();
  res.setHeader("Cache-Control", "no-store");
  const { session_id: id = "" } = await corpo(req);
  if (/^demo_/.test(id) && modoDemo()) return res.status(200).json({ ok: true, demo: true });
  if (!ID_OK.test(String(id))) return res.status(400).json({ erro: "session_id" });
  const site = siteDe(req);
  let s;
  try {
    s = await stripe("GET", `/checkout/sessions/${id}`, { expand: ["payment_intent"] });
  } catch (e) {
    console.error(e);
    return res.status(502).json({ erro: "stripe" });
  }
  if (!s.metadata || s.metadata.origem !== ORIGEM || s.metadata.plano === UPSELL.chave) return res.status(404).json({ erro: "pedido" });
  if (s.payment_status !== "paid") return res.status(409).json({ erro: "nao_pago" });

  const pi = s.payment_intent && typeof s.payment_intent === "object" ? s.payment_intent : null;
  const cartao = pi && (typeof pi.payment_method === "string" ? pi.payment_method : pi.payment_method && pi.payment_method.id);
  const email = (s.customer_details && s.customer_details.email) || undefined;
  if (s.customer && cartao) {
    try {
      const novo = await stripe("POST", "/payment_intents", {
        amount: UPSELL.preco, currency: MOEDA, customer: s.customer, payment_method: cartao,
        off_session: true, confirm: true, description: UPSELL.nome, receipt_email: email,
        metadata: { origem: ORIGEM, tipo: "upsell-1clique", upsell_de: s.id }
      }, { idempotencyKey: `upsell-${s.id}` });
      if (novo.status === "succeeded") return res.status(200).json({ ok: true });
    } catch (e) {
      // authentication_required (3D Secure), card_declined etc.: segue para o checkout normal
      console.error("upsell 1 clique:", e.code || "", e.decline || "", e.message);
    }
  }
  try {
    return res.status(200).json({ ok: false, redirect: await checkoutReserva(site, s) });
  } catch (e) {
    console.error(e);
    return res.status(502).json({ erro: "stripe" });
  }
};
