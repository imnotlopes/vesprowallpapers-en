// GET /api/pedido?session_id=cs_... → resumo da compra para a página de obrigado
// (o que foi comprado, total para o pixel, se o upsell de 1 clique está disponível e o link da área de membros).
const { stripe, modoDemo } = require("./_stripe");
const { PLANOS, UPSELL, MEMBROS, ORIGEM } = require("./_ofertas");

const ID_OK = /^cs_(test|live)_[A-Za-z0-9]+$/;

// O upsell já foi comprado para esta compra? (pagamento com metadata.upsell_de = id da sessão)
async function upsellFeito(sessionId) {
  try {
    const r = await stripe("GET", "/payment_intents/search", { query: `metadata['upsell_de']:'${sessionId}' AND status:'succeeded'`, limit: 1 });
    return (r.data || []).length > 0;
  } catch (e) {
    return false; // sem busca (permissão/região): a proteção contra cobrança dupla fica na chave de idempotência do upsell
  }
}

function demo(chave) {
  const p = PLANOS[chave] || PLANOS.complete;
  const bump = /bump/.test(chave);
  const itens = [{ nome: p.nome, valor: p.preco }].concat(bump ? [{ nome: "VESPRO™ Shadows Collection", valor: 299 }] : []);
  return { demo: true, pago: true, email: "you@example.com", plano: chave, itens, total: itens.reduce((s, i) => s + i.valor, 0),
    moeda: "usd", upsell: chave === "archive" ? null : { nome: UPSELL.nome, preco: UPSELL.preco, desc: UPSELL.desc }, membros: MEMBROS };
}

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  const id = String((req.query && req.query.session_id) || new URL(req.url, "http://local").searchParams.get("session_id") || "");
  if (/^demo_/.test(id) && modoDemo()) return res.status(200).json(demo(id.slice(5)));
  if (!ID_OK.test(id)) return res.status(400).json({ erro: "session_id" });
  try {
    const s = await stripe("GET", `/checkout/sessions/${id}`, { expand: ["line_items"] });
    if (!s.metadata || s.metadata.origem !== ORIGEM) return res.status(404).json({ erro: "pedido" });
    const pago = s.payment_status === "paid";
    const itens = ((s.line_items && s.line_items.data) || []).map((l) => ({ nome: l.description, valor: l.amount_total }));
    const ehUpsell = s.metadata.plano === UPSELL.chave;
    const jaTem = ehUpsell || (pago && (await upsellFeito(s.id)));
    res.status(200).json({
      pago, email: (s.customer_details && s.customer_details.email) || "", plano: s.metadata.plano || "",
      itens, total: s.amount_total || 0, moeda: s.currency || "usd",
      upsell: pago && !jaTem ? { nome: UPSELL.nome, preco: UPSELL.preco, desc: UPSELL.desc } : null,
      upsellComprado: !ehUpsell && jaTem, membros: MEMBROS
    });
  } catch (e) {
    console.error(e);
    res.status(502).json({ erro: "stripe" });
  }
};
