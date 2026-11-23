// GET /api/checkout?plan=essential|complete|complete-offer (+ UTMs) → cria a compra na Stripe e redireciona.
// - Preço sempre de _ofertas.js (nunca do navegador).
// - Order bumps: "optional_items" da Stripe (o cliente marca "adicionar" dentro do checkout). Só os que têm price_... em BUMPS.
// - Salva o cartão para o upsell de 1 clique na página de obrigado (setup_future_usage = off_session).
// - Sem STRIPE_SECRET_KEY fora da produção: modo demonstração (vai direto para a página de obrigado de teste).
const { stripe, siteDe, modoDemo, imagens } = require("./_stripe");
const { MOEDA, PLANOS, BUMPS, ORIGEM } = require("./_ofertas");

const PASSA = /^(utm_(source|medium|campaign|content|term)|fbclid|gclid|ttclid|src|sck)$/;

module.exports = async (req, res) => {
  if (req.method !== "GET") return res.status(405).end();
  const url = new URL(req.url, "http://local");
  const chave = String(url.searchParams.get("plan") || "");
  const plano = PLANOS[chave];
  if (!plano) return res.status(404).send("Unknown plan");
  const site = siteDe(req);
  res.setHeader("Cache-Control", "no-store");

  if (modoDemo()) {
    res.writeHead(303, { Location: `${site}/thank-you/?session_id=demo_${encodeURIComponent(chave)}` });
    return res.end();
  }

  // origem da visita (UTMs do anúncio) vai junto, para saber qual campanha vendeu
  const meta = { origem: ORIGEM, plano: chave };
  url.searchParams.forEach((v, k) => { if (PASSA.test(k) && v) meta[k.slice(0, 40)] = String(v).slice(0, 200); });

  const bumps = BUMPS.filter((b) => /^price_/.test(b.price));
  try {
    const session = await stripe("POST", "/checkout/sessions", {
      mode: "payment",
      locale: "auto",
      line_items: [{ quantity: 1, price_data: { currency: MOEDA, unit_amount: plano.preco, product_data: { name: plano.nome, description: plano.desc, images: imagens(site, plano.imagem) } } }],
      optional_items: bumps.length ? bumps.map((b) => ({ price: b.price, quantity: 1 })) : undefined,
      customer_creation: "always",
      payment_intent_data: {
        setup_future_usage: "off_session",          // guarda o cartão para o upsell de 1 clique
        description: plano.nome,
        metadata: { origem: ORIGEM, plano: chave }
      },
      custom_text: { submit: { message: "Instant access after payment. Your card is saved securely by Stripe, so you can add an extra collection with one click on the next page." } },
      success_url: `${site}/thank-you/?session_id={CHECKOUT_SESSION_ID}`,
      cancel_url: `${site}/#oferta`,
      client_reference_id: meta.utm_campaign ? String(meta.utm_campaign).replace(/[^\w.-]/g, "").slice(0, 200) || undefined : undefined,
      metadata: meta
    });
    res.writeHead(303, { Location: session.url });
    res.end();
  } catch (e) {
    console.error(e);
    res.status(502).send("Checkout is temporarily unavailable. Please try again in a minute.");
  }
};
