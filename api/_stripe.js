// Cliente mínimo da API da Stripe (sem SDK) + verificação da assinatura do webhook.
// Mesmo jeito do site da marca (vespro-brand/api/_lib/stripe.js). A chave fica só na Vercel (STRIPE_SECRET_KEY).
const crypto = require("crypto");

const API = "https://api.stripe.com/v1";

// Converte objeto aninhado no formato de formulário da Stripe: a[b][0][c]=x
function toForm(obj, prefix = "", out = new URLSearchParams()) {
  for (const [k, v] of Object.entries(obj)) {
    if (v === undefined || v === null) continue;
    const key = prefix ? `${prefix}[${k}]` : k;
    if (typeof v === "object") toForm(v, key, out);
    else out.append(key, String(v));
  }
  return out;
}

class StripeError extends Error {
  constructor(status, err) {
    super(`Stripe ${status}: ${(err && err.message) || "erro"}`);
    this.status = status;
    this.code = err && err.code;
    this.decline = err && err.decline_code;
    this.raw = err || {};
  }
}

async function stripe(method, path, params, opts = {}) {
  const key = process.env.STRIPE_SECRET_KEY;
  if (!key) throw new Error("STRIPE_SECRET_KEY não configurada");
  const url = method === "GET" && params ? `${API}${path}?${toForm(params)}` : `${API}${path}`;
  const headers = { Authorization: `Bearer ${key}`, "Content-Type": "application/x-www-form-urlencoded" };
  if (opts.idempotencyKey) headers["Idempotency-Key"] = opts.idempotencyKey;
  const res = await fetch(url, { method, headers, body: method === "GET" ? undefined : toForm(params || {}) });
  const data = await res.json();
  if (!res.ok) throw new StripeError(res.status, data && data.error);
  return data;
}

// Valida o cabeçalho Stripe-Signature (t=…,v1=…) contra o corpo bruto. Tolerância de 5 minutos.
function verifyWebhook(rawBody, header, secret, toleranceSec = 300) {
  if (!header || !secret) return false;
  const parts = Object.fromEntries(header.split(",").map((kv) => kv.split("=")).filter((p) => p.length === 2).map(([k, v]) => [k.trim(), v.trim()]));
  const sigs = header.split(",").filter((p) => p.trim().startsWith("v1=")).map((p) => p.trim().slice(3));
  const t = Number(parts.t);
  if (!t || !sigs.length) return false;
  if (Math.abs(Date.now() / 1000 - t) > toleranceSec) return false;
  const expected = crypto.createHmac("sha256", secret).update(`${t}.${rawBody}`).digest("hex");
  return sigs.some((s) => s.length === expected.length && crypto.timingSafeEqual(Buffer.from(s), Buffer.from(expected)));
}

async function readRaw(req) {
  const chunks = [];
  for await (const c of req) chunks.push(typeof c === "string" ? Buffer.from(c) : c);
  return Buffer.concat(chunks).toString("utf8");
}

// Endereço do site que recebeu a visita (serve para produção, prévia da Vercel e teste local).
function siteDe(req) {
  if (process.env.SITE_URL) return process.env.SITE_URL.replace(/\/$/, "");
  const host = String(req.headers["x-forwarded-host"] || req.headers.host || "").split(",")[0].trim();
  const proto = String(req.headers["x-forwarded-proto"] || (/^(localhost|127\.)/.test(host) ? "http" : "https")).split(",")[0].trim();
  return `${proto}://${host}`;
}

// Sem chave e fora da produção (teste local ou prévia): modo demonstração, nada é cobrado.
const modoDemo = () => !process.env.STRIPE_SECRET_KEY && process.env.VERCEL_ENV !== "production";

// Capa do produto no checkout: a Stripe busca a imagem pela internet, então só vai com endereço público (https).
const imagens = (site, caminho) => (caminho && /^https:\/\//.test(site) ? [site + caminho] : undefined);

module.exports = { imagens, stripe, toForm, verifyWebhook, readRaw, siteDe, modoDemo, StripeError };
