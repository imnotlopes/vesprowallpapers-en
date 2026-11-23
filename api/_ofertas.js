// Ofertas da landing em inglês (Stripe, dólar). Os PREÇOS COBRADOS saem daqui, nunca do navegador.
// Os textos da página (preço que aparece) ficam em _build/gerar.py: mudou aqui, mude lá também.
// Valores em centavos de dólar.
const MOEDA = "usd";

// Planos da página (botões). "produto" é o nome que a área de membros reconhece (api/membros-compra do projeto BR):
// "Essential" libera a Essencial (75), "Complete Collection" libera a Completa (150), "Complete Archive" libera o Acervo.
const PLANOS = {
  essential: {
    imagem: "/assets/checkout/essential.jpg",   // capa que aparece no checkout da Stripe
    nome: "VESPRO™ Essential Collection",
    produto: "Essential Collection",
    preco: 690,
    desc: "75 impasto oil painting wallpapers in 4K, with laptop and phone versions. One-time payment, lifetime access."
  },
  complete: {
    imagem: "/assets/checkout/complete.jpg",   // capa que aparece no checkout da Stripe
    nome: "VESPRO™ Complete Collection",
    produto: "Complete Collection",
    preco: 990,
    desc: "150 impasto oil painting wallpapers in 4K: laptop, phone, lock screen, ultrawide and iPad. One-time payment, lifetime access."
  },
  "complete-offer": {
    imagem: "/assets/checkout/complete.jpg",   // capa que aparece no checkout da Stripe
    nome: "VESPRO™ Complete Collection (Special Offer)",
    produto: "Complete Collection",
    preco: 790,
    desc: "150 impasto oil painting wallpapers in 4K: laptop, phone, lock screen, ultrawide and iPad. One-time payment, lifetime access."
  }
};

// ORDER BUMPS (aparecem DENTRO do checkout da Stripe como "adicionar"): a Stripe só aceita preço já criado no painel.
// Para ligar: criar o produto e o preço no painel da Stripe (Catálogo de produtos) e colar o ID do preço (price_...) em "price".
// Sem ID, o bump fica desligado e o checkout funciona normal.
// Criados em 22/11/2026 na conta Vespro Wallpapers (pagamento único, USD).
// "produto" = nome que a área de membros reconhece. O nome do produto na Stripe precisa conter "Shadows" / "Sporting" / "Movies".
const BUMPS = [
  { chave: "shadows", price: "price_1Uemzj1dGq8JPwqxCsdSvavZ", produto: "Shadows Collection", nome: "VESPRO™ Shadows Collection", preco: 299 },
  { chave: "sporting", price: "price_1Uen0O1dGq8JPwqx5hD3AQrj", produto: "Sporting Collection", nome: "VESPRO™ Sporting Collection", preco: 249 },
  { chave: "movies", price: "price_1Uen0k1dGq8JPwqxboAoEALa", produto: "Movies", nome: "VESPRO™ Movies", preco: 299 }
  // Personagens podem aparecer na landing e nos checkouts (regra do dono, 22/11/2026); só o site da marca não mostra.
];

// UPSELL de 1 clique na página de obrigado (cobra o mesmo cartão, sem digitar de novo).
const UPSELL = {
  chave: "archive",
  imagem: "/assets/checkout/archive.jpg",
  nome: "VESPRO™ Complete Archive · VIP Access",
  produto: "Complete Archive",
  preco: 999,
  desc: "Every VESPRO™ collection in one folder: the 150, Shadows, Sporting and 200+ exclusive extras, plus every new collection we release, at no extra cost."
};

// Área de membros worldwide (onde o cliente baixa). Trocar por https://members.vesprowallpapers.com quando o domínio estiver ligado.
const MEMBROS = "https://vesprowallpapers.vercel.app/members/";

// Marca que separa as compras desta landing das do site da marca (o webhook daqui só cuida destas).
const ORIGEM = "landing-en";

module.exports = { MOEDA, PLANOS, BUMPS, UPSELL, MEMBROS, ORIGEM };
