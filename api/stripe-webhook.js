// POST /api/stripe-webhook  (endereço cadastrado na Stripe, assinatura conferida com STRIPE_WEBHOOK_SECRET)
// Libera a compra na ÁREA DE MEMBROS worldwide: repassa para a função api/membros-compra do projeto BR
// (MEMBROS_COMPRA_URL, senha MEMBROS_WEBHOOK_KEY) com o nome de CADA coleção comprada, inclusive os order bumps.
// Por que daqui e não direto: os order bumps (optional_items) não vêm no aviso da Stripe; só consultando as linhas
// da compra dá para saber quais o cliente marcou. O upsell de 1 clique também não é uma "sessão de checkout".
// Eventos: checkout.session.completed, checkout.session.async_payment_succeeded, payment_intent.succeeded, charge.refunded.
// Só cuida das compras desta landing (metadata.origem = "landing-en"); o resto da conta (site da marca etc.) é ignorado.
const { stripe, verifyWebhook, readRaw } = require("./_stripe");
const { PLANOS, BUMPS, UPSELL, ORIGEM } = require("./_ofertas");

const MEMBROS_COMPRA = process.env.MEMBROS_COMPRA_URL || "https://vesprowallpapers.vercel.app/api/membros-compra";

// Nome de coleção (como a área de membros reconhece) de cada linha da compra
function produtosDaSessao(s, linhas) {
  const nomes = [];
  const plano = s.metadata.plano === UPSELL.chave ? UPSELL : PLANOS[s.metadata.plano];
  for (const l of linhas) {
    const desc = String(l.description || "");
    const priceId = (l.price && l.price.id) || "";
    const bump = BUMPS.find((b) => (b.price && b.price === priceId) || desc.toLowerCase().includes(b.chave));
    if (bump) nomes.push(bump.produto);
    else if (plano && (desc === plano.nome || !nomes.includes(plano.produto))) nomes.push(plano.produto);
  }
  if (!nomes.length && plano) nomes.push(plano.produto);
  return [...new Set(nomes)];
}

// Monta o aviso no formato que a api/membros-compra lê (igual a um aviso da Stripe, com produto_N_nome nos metadados)
function aviso(pedido, tipo, email, valorCentavos, moeda, nomes) {
  const metadata = {};
  nomes.forEach((n, i) => { metadata[`produto_${i + 1}_nome`] = n; });
  return { id: pedido, type: tipo, data: { object: { id: pedido, object: "checkout.session", payment_status: tipo === "charge.refunded" ? "refunded" : "paid",
    amount_total: valorCentavos, currency: moeda, customer_details: { email }, metadata } } };
}

async function repassar(payload) {
  const chave = process.env.MEMBROS_WEBHOOK_KEY;
  if (!chave) throw new Error("MEMBROS_WEBHOOK_KEY não configurada");
  const r = await fetch(`${MEMBROS_COMPRA}?plataforma=stripe&chave=${encodeURIComponent(chave)}`, {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload)
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`membros-compra ${r.status}`);
  return j.resultado || "";
}

async function tratar(event) {
  const o = event.data && event.data.object;
  if (!o) return "sem objeto";

  if (event.type === "checkout.session.completed" || event.type === "checkout.session.async_payment_succeeded") {
    if (!o.metadata || o.metadata.origem !== ORIGEM) return "ignorado (outra origem)";
    if (o.payment_status !== "paid") return "ignorado (não pago ainda)";
    const linhas = (await stripe("GET", `/checkout/sessions/${o.id}/line_items`, { limit: 20 })).data || [];
    const email = (o.customer_details && o.customer_details.email) || "";
    return repassar(aviso(o.id, "checkout.session.completed", email, o.amount_total || 0, o.currency, produtosDaSessao(o, linhas)));
  }

  if (event.type === "payment_intent.succeeded") {
    // só o upsell de 1 clique (os pagamentos que nascem de um checkout já entram pelo evento da sessão)
    if (!o.metadata || o.metadata.origem !== ORIGEM || o.metadata.tipo !== "upsell-1clique") return "ignorado";
    let email = o.receipt_email || "";
    if (!email && o.customer) email = (await stripe("GET", `/customers/${o.customer}`)).email || "";
    return repassar(aviso(o.id, "checkout.session.completed", email, o.amount_received || o.amount || 0, o.currency, [UPSELL.produto]));
  }

  if (event.type === "charge.refunded") {
    if (!o.payment_intent) return "ignorado";
    const pi = await stripe("GET", `/payment_intents/${o.payment_intent}`);
    if (!pi.metadata || pi.metadata.origem !== ORIGEM) return "ignorado (outra origem)";
    let pedido = pi.id;
    if (pi.metadata.tipo !== "upsell-1clique") {
      const ss = await stripe("GET", "/checkout/sessions", { payment_intent: pi.id, limit: 1 });
      if (ss.data && ss.data[0]) pedido = ss.data[0].id;
    }
    const email = (o.billing_details && o.billing_details.email) || o.receipt_email || pi.receipt_email || "";
    return repassar(aviso(pedido, "charge.refunded", email, o.amount_refunded || 0, o.currency, []));
  }
  return "ignorado (" + event.type + ")";
}

module.exports = async (req, res) => {
  if (req.method !== "POST") return res.status(405).end();
  const raw = await readRaw(req);
  if (!verifyWebhook(raw, req.headers["stripe-signature"], process.env.STRIPE_WEBHOOK_SECRET)) return res.status(400).send("Invalid signature");
  let event;
  try { event = JSON.parse(raw); } catch (e) { return res.status(400).send("Invalid JSON"); }
  try {
    const resultado = await tratar(event);
    return res.status(200).json({ ok: true, resultado });
  } catch (e) {
    console.error(event.type, e.message);
    return res.status(500).json({ ok: false }); // 500 faz a Stripe tentar de novo
  }
};

module.exports._teste = { produtosDaSessao, aviso };
