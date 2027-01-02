# -*- coding: utf-8 -*-
"""Página da MUNDPAY em endereço separado: us.vesprowallpapers.com/wallpapers/

Lê index.html (a página dos EUA, da KashPay) e gera wallpapers/index.html com os checkouts da Mundpay, o preço de lá
(Complete a US$ 17,90) e só pinturas sem personagem, sem pessoa real e sem marca (pedido da análise da Mundpay).
Não mexe na página da KashPay. Imagens próprias: _build/mundpay_imagens.py. Rodar de novo sempre que o index.html mudar:
  python -X utf8 _build/gerar_mundpay.py
"""
import io, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://us.vesprowallpapers.com/wallpapers/"
CK = "https://checkout.mundpay.com/"
# pinturas aprovadas uma a uma (02/01/2027)
DESK = {6, 8, 11, 12, 14, 17, 22, 27, 29, 30, 34, 35, 41, 42, 43, 44, 45, 47, 49, 51} | set(range(60, 71))
CEL = {5, 6, 9, 11, 12, 13, 14, 16, 19, 23, 24, 25, 26, 27, 28, 30, 31}
# marcador do começo da seção -> (trocas do computador, trocas do celular)
TROCAS = [
    ("<!-- 1. HERO -->", {39: 60, 50: 62, 52: 66, 40: 65, 1: 8, 2: 61, 25: 34, 4: 69, 32: 14}, {1: 24, 2: 12, 22: 30, 4: 31, 10: 13}),
    ("<!-- 2. GALERIA -->", {46: 64, 48: 35, 39: 60, 3: 63, 5: 6, 53: 67, 9: 27, 54: 68, 10: 22, 13: 11, 55: 70, 15: 29, 16: 43, 56: 62,
                            22: 60, 26: 69, 57: 51, 28: 34, 58: 61}, {12: 26, 15: 25, 3: 27, 8: 28}),
    ("<!-- 3. ESTILO -->", {}, {}),
    ("<!-- 4. ANTES / DEPOIS -->", {}, {}),
    ("<!-- 5. TUDO QUE VOCÊ RECEBE -->", {50: 62, 36: 65}, {}),
    ("<!-- 6. COMUNIDADE -->", {52: 66, 40: 42}, {}),
    ("<!-- 7. OFERTA + POP-UP UPSELL -->", {1: 8, 25: 69}, {}),
    ("<!-- 8. FAQ -->", {46: 64, 48: 35}, {}),
]


def troca(h, de, para, n=1):
    if h.count(de) != n:
        sys.exit("PAREI: esperava %d vez(es) e achei %d: %s" % (n, h.count(de), de[:90]))
    return h.replace(de, para)


h = io.open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
h = re.sub(r"<!-- GERADO por .*?-->", "<!-- GERADO por _build/gerar_mundpay.py a partir do index.html dos EUA. Não edite aqui. -->", h, count=1)

# 1) artes, seção por seção
pos = [h.index(m) for m, _, _ in TROCAS] + [len(h)]
partes = [h[:pos[0]]]
for (m, desk, cel), a, b in zip(TROCAS, pos, pos[1:]):
    usados = set()

    def t(x, desk=desk, cel=cel):
        mapa = desk if x.group(2) == "desktop" else cel
        n = int(x.group(4))
        if n in mapa:
            usados.add((x.group(2), n))
        return x.group(1) + "%02d" % mapa.get(n, n) + x.group(5)
    s = re.sub(r"(assets/(desktop|celular)/(\w+/)?)(\d\d)((?:-\d+)?\.webp)", t, h[a:b])
    falta = {("desktop", n) for n in desk} | {("celular", n) for n in cel}
    if falta - usados:
        sys.exit("PAREI em %s: troca sem uso %s" % (m, falta - usados))
    partes.append(s)
h = "".join(partes)

# 2) antes e depois, e o vídeo da área só com pinturas limpas
h = re.sub(r"assets/antes-depois/(antes|depois)(-820)?\.webp\?v=\w+", r"assets/antes-depois/mp-\1\2.webp?v=1", h)
h = h.replace('width="1400" height="788"', 'width="1138" height="640"')
h = re.sub(r"assets/video/members-area(-poster\.webp|\.mp4)\?v=\d+", r"assets/video/mp-members-area\1?v=1", h)

# 3) comunidade: só as fotos e conversas reais em que aparece pintura limpa, numa fileira só, sem repetir
ETIQUETA = '<div class="absolute top-3 left-3"><span class="liquid-glass block rounded-full px-3 py-1 text-[10px] tracking-[1.5px] uppercase text-foreground/90">Customer photo</span></div>'
ITENS = [
    ("depoimentos/chat-1.webp?v=lg1", "WhatsApp conversation: a customer shares a photo of their laptop with the wallpaper and says they love it", 1141, 1240, ""),
    ("comunidade/ambiente-setup.webp?v=lg1", "Customer with a Vespro wallpaper on a two monitor setup", 1200, 900, ETIQUETA),
    ("depoimentos/ig-4.webp?v=en1", "", 540, 960, ""),
    ("depoimentos/mp-chat-5.webp?v=1", "Instagram conversation: a customer shares the panther wallpaper on a laptop and says it is really nice", 955, 1164, ""),
]
alt4 = re.search(r'ig-4\.webp\?v=en1" alt="" data-alt="([^"]+)"', h)
ITENS[2] = (ITENS[2][0], alt4.group(1)) + ITENS[2][2:]
fileira = '<div class="mp-fila reveal" style="transition-delay: 0.18s;">' + "".join(
    '<div class="cm-card mp-item" style="--r: %.4f;"><img data-src="assets/%s" alt="" data-alt="%s" width="%d" height="%d" loading="lazy" decoding="async">%s</div>' % (w / a, src, alt, w, a, et)
    for src, alt, w, a, et in ITENS) + "</div>\n"
ini = h.index("<!-- Mural em movimento")
fim = h.index('<div class="max-w-6xl mx-auto">', ini)
h = h[:ini] + fileira + h[fim:]
h = troca(h, ".cm-row2{margin-top:16px}\n", ".cm-row2{margin-top:16px}\n.mp-fila{display:flex;gap:16px;justify-content:safe center;overflow-x:auto;margin:0 -1.5rem;padding:4px 1.5rem 40px;scrollbar-width:none;scroll-snap-type:x proximity}\n.mp-fila::-webkit-scrollbar{display:none}\n.mp-item{flex:none;height:300px;width:calc(300px * var(--r));scroll-snap-align:center}\n@media (min-width:768px){.mp-fila{gap:20px}.mp-item{height:330px;width:calc(330px * var(--r))}}\n")

# 4) preço e checkouts da Mundpay
h = re.sub(r"  checkout: \{.*?\n  \}", lambda m: """  checkout: {
    completa: "%s01a2c9b8-00e6-73b4-bf80-fb473b2c2c4d",         // VESPRO™ Complete Collection · $17.90 (card button, Mundpay)
    completaUpsell: "%s01a2c9dc-0b22-71da-9eee-f94b466ff2ee",   // VESPRO™ Complete Collection (Special Offer) · $14.90 (pop-up, Mundpay)
    essencial: "%s01a2c9bc-611b-7253-a520-29ecba800771"         // VESPRO™ Essential Collection · $9.90 (pop-up, "no thanks", Mundpay)
  }""" % (CK, CK, CK), h, count=1, flags=re.S)
h = troca(h, "</span>$19.90</p>", "</span>$17.90</p>")
h = troca(h, "less than 14 cents per wallpaper", "less than 12 cents per wallpaper")
h = troca(h, 'data-checkout="completa" data-value="19.90"', 'data-checkout="completa" data-value="17.90"')
h = troca(h, '<span class="line-through">US$19.90</span>', '<span class="line-through">US$17.90</span>')
h = h.replace("O checkout da KashPay já dispara o InitiateCheckout oficial (mesmo pixel)", "O InitiateCheckout oficial é do checkout da Mundpay")

# 5) endereço próprio, fora do Google, imagem de compartilhar limpa, sem a neve de Natal
h = troca(h, '<link rel="canonical" href="https://us.vesprowallpapers.com/" />', '<link rel="canonical" href="%s" />\n<meta name="robots" content="noindex" />' % URL)
h = troca(h, '<meta property="og:url" content="https://us.vesprowallpapers.com/" />', '<meta property="og:url" content="%s" />' % URL)
h = troca(h, "assets/og/vespro-en-1200x630.jpg?v=lg2", "assets/og/vespro-mp-1200x630.jpg?v=1")
h = troca(h, '<script defer src="assets/natal/neve.js?v=2"></script>\n', "")
h = re.sub(r"(?<![/\w.])assets/", "/assets/", h)
h = troca(h, 'href="favicon.ico', 'href="/favicon.ico')

# 6) conferência final: nada pode sobrar
artes = {(a, int(n)) for a, n in re.findall(r"assets/(desktop|celular)/(?:\w+/)?(\d\d)(?:-\d+)?\.webp", h)}
ruins = [x for x in artes if x[1] not in (DESK if x[0] == "desktop" else CEL)]
sobra = [s for s in ("kashpay", "19.90", "neve.js", "cm-track cursor", "3-monitores", "setup-gato", "notebook-56", "ambiente-tablet", "ambiente-desktop", "ambiente-notebook",
                     "ig-1.", "ig-3.", "chat-2.", "chat-3.", "chat-4.", "vespro-en-1200") if s in h.lower()]
arq = {a for a in re.findall(r"(?<=[\"' (,])/(assets/[\w./-]+)", h)}
somem = [a for a in arq if not os.path.exists(os.path.join(RAIZ, a))]
if ruins or sobra or somem:
    sys.exit("PAREI: artes %s sobras %s arquivos que não existem %s" % (ruins, sobra, somem))
os.makedirs(os.path.join(RAIZ, "wallpapers"), exist_ok=True)
io.open(os.path.join(RAIZ, "wallpapers", "index.html"), "w", encoding="utf-8", newline="\n").write(h)
print("wallpapers/index.html ok:", len(artes), "artes,", len(arq), "arquivos,", len(h), "letras")
