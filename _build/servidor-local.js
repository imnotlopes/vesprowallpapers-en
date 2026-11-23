// Servidor de teste local (no ar quem faz isso é a Vercel): serve a página e roda as funções de api/.
// Uso: node _build/servidor-local.js [porta]   (padrão 5174)
// Sem STRIPE_SECRET_KEY o checkout entra em MODO DEMONSTRAÇÃO: vai direto para a página de obrigado, nada é cobrado.
// /api/geo responde com o arquivo api/geo (cotação salva), para testar a moeda local.
const http = require("http");
const fs = require("fs");
const path = require("path");

const RAIZ = path.join(__dirname, "..");
const PORTA = Number(process.argv[2] || 5174);
const TIPOS = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".json": "application/json",
  ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".svg": "image/svg+xml", ".ico": "image/x-icon",
  ".woff2": "font/woff2", ".mp4": "video/mp4", ".pdf": "application/pdf" };

// imita os ajudantes da Vercel (res.status().json() / .send(), req.query)
function vercelizar(req, res, url) {
  req.query = Object.fromEntries(url.searchParams);
  res.status = (c) => { res.statusCode = c; return res; };
  res.json = (o) => { res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(o)); return res; };
  res.send = (s) => { res.end(typeof s === "string" ? s : JSON.stringify(s)); return res; };
}

http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  let p = decodeURIComponent(url.pathname);
  try {
    if (p === "/api/geo") {
      res.setHeader("Content-Type", "application/json");
      return res.end(fs.readFileSync(path.join(RAIZ, "api", "geo")));
    }
    const api = p.match(/^\/api\/([a-z-]+)$/);
    if (api && !api[1].startsWith("_")) {
      const arq = path.join(RAIZ, "api", api[1] + ".js");
      if (!fs.existsSync(arq)) { res.statusCode = 404; return res.end("not found"); }
      delete require.cache[require.resolve(arq)];
      vercelizar(req, res, url);
      return await require(arq)(req, res);
    }
    if (p.endsWith("/")) p += "index.html";
    const arq = path.join(RAIZ, p);
    if (!arq.startsWith(RAIZ) || !fs.existsSync(arq) || fs.statSync(arq).isDirectory()) {
      if (fs.existsSync(arq) && fs.statSync(arq).isDirectory()) { res.writeHead(301, { Location: p + "/" }); return res.end(); }
      res.statusCode = 404; return res.end("not found");
    }
    res.setHeader("Content-Type", TIPOS[path.extname(arq).toLowerCase()] || "application/octet-stream");
    fs.createReadStream(arq).pipe(res);
  } catch (e) {
    console.error(e);
    res.statusCode = 500; res.end("erro: " + e.message);
  }
}).listen(PORTA, "127.0.0.1", () => console.log(`landing EN (Stripe) em http://127.0.0.1:${PORTA}`));
