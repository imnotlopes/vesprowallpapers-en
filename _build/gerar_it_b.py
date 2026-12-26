# Página B da Itália (teste A/B do checkout): a mesma página de it/, com o checkout da HOTMART (PayPal, Apple Pay e cartão).
# Lê it/ (gerado antes por gerar_it.py) e escreve it/b/. No ar: https://it.vesprowallpapers.com/b/
#   PYTHONIOENCODING=utf8 python _build/gerar_it_b.py [--rascunho | --provisorio]
# --provisorio: só as 2 landings, ainda com os checkouts da KashPay e SEM prometer PayPal, para a URL existir enquanto
#   a Hotmart não aprova os produtos. O upsell depois da compra é o da página A.
# Preencher HOTMART e WIDGET com os códigos do painel (ids em _build/it-hotmart/ids.md).
import io, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
IT, B = os.path.join(RAIZ, 'it'), os.path.join(RAIZ, 'it', 'b')

# chave = checkout da KashPay na página A; valor = 'CODIGO?off=OFERTA' do link de pagamento da Hotmart
HOTMART = {
    'checkout-1798248774636': 'K109193754W?off=2w0itawh',  # Essential Collection 7,90
    'checkout-1798248795287': 'N109194463J?off=fgp77a8j',  # Complete Collection 15,90
    'checkout-1798248816698': 'N109194463J?off=jgsszg32',  # Complete Collection (Special Offer) 11,90
    'checkout-1798248936125': 'J109194470Q?off=3vnkcikt',  # Movies Collection 7,90
    'checkout-1798248955561': 'F109194478B?off=75zwrc22',  # Movies + Signature Collection 15,90
    'checkout-1798248975850': 'F109194478B?off=ytmnj6qm',  # Movies + Signature Collection (Special Offer) 11,90
}
# widget do Funil de Vendas ("Código do Widget" no painel): os botões de aceitar e recusar são desenhados pela Hotmart
WIDGET = '''<div id="hotmart-sales-funnel"></div>
<script src="https://checkout.hotmart.com/lib/hotmart-checkout-elements.js"></script>
<script>checkoutElements.init('salesFunnel').mount('#hotmart-sales-funnel');</script>'''
WIDGET_CONFERIDO = True  # igual ao "Widget Code" do funil no painel, conferido em 26/12/2026

faltam = [k for k, v in HOTMART.items() if not v]
rascunho = '--rascunho' in sys.argv
provisorio = '--provisorio' in sys.argv
if not provisorio and (faltam or not WIDGET_CONFERIDO) and not rascunho:
    sys.exit('Faltam %d links da Hotmart (ou conferir o WIDGET). Use --rascunho para gerar mesmo assim.' % len(faltam))

VARIANTES = ('essential', 'complete-offer', 'complete', 'movies', 'movies-signature', 'movies-signature-offer')
PAGINAS = ['index.html', 'movies/index.html'] + ['%s/%s/index.html' % (p, v) for p in ('complete-archive', 'collections') for v in VARIANTES]
if provisorio: PAGINAS = PAGINAS[:2]
erros = []

def assets(html):
    """it/b/ fica uma pasta abaixo: os caminhos relativos viram absolutos (/assets/...)"""
    html = re.sub(r'(?:\.\./)+(assets/|favicon\.ico)', r'/\1', html)
    return re.sub(r'(?<![\w/.\-])(assets/|favicon\.ico)', r'/\1', html)

def salvar(rel, html):
    d = os.path.join(B, rel); os.makedirs(os.path.dirname(d), exist_ok=True)
    io.open(d, 'w', encoding='utf8', newline='').write(html)

for rel in PAGINAS:
    h = assets(io.open(os.path.join(IT, rel), encoding='utf8').read())
    def troca(de, para, n=None):
        global h
        q = h.count(de)
        if not q or (n and q != n): erros.append('%s: achei %d de %r' % (rel, q, de[:70]))
        h = h.replace(de, para)
    troca("clarity('set', 'funil', 'it')", "clarity('set', 'funil', 'it-b')") if "clarity('set', 'funil', 'it')" in h else None
    if rel in ('index.html', 'movies/index.html'):
        if 'name="robots"' not in h:
            troca('<link rel="canonical"', '<meta name="robots" content="noindex, follow" />\n<link rel="canonical"', 1)
        if provisorio:
            if len(set(re.findall(r'checkout\.kashpay\.com/checkout/checkout-\d+', h))) != 3: erros.append(rel + ': esperava 3 checkouts da KashPay')
            if re.search(r'PayPal|hotmart', h, re.I): erros.append(rel + ': fala em PayPal/Hotmart no modo provisório')
            if re.search(r'["\'(,\s](?:\.\./)+assets', h): erros.append(rel + ': sobrou caminho relativo')
            salvar(rel, h); continue
        for k, v in HOTMART.items():
            alvo = 'https://checkout.kashpay.com/checkout/' + k
            if alvo in h: h = h.replace(alvo, 'https://pay.hotmart.com/%s&checkoutMode=10' % v if v else '#hotmart-falta-o-link')
        troca('Pagamento sicuro · accesso immediato', 'Paga con PayPal, Apple Pay o carta · accesso immediato')
        # a Hotmart mostra a origem da venda no campo sck: junta os UTMs nele, com "b" na frente
        troca('        a.href=u.toString();', "        if(!u.searchParams.has('sck')) u.searchParams.set('sck',['b',p.utm_source,p.utm_campaign,p.utm_content].filter(Boolean).join('-').replace(/[^\\w.-]+/g,'_').slice(0,100));\n        a.href=u.toString();", 1)
        troca('// O checkout da KashPay já dispara o InitiateCheckout oficial (mesmo pixel); aqui só um evento próprio do clique, para não duplicar', '// O checkout da Hotmart dispara o InitiateCheckout e o Purchase (mesmo pixel, ligado no painel); aqui só um evento próprio do clique', 1)
        h = h.replace(', KashPay)', ', Hotmart)')
    else:
        troca('<script src="https://checkout.kashpay.com/scripts/upsell-processor.js"></script>\n', '', 1)
        h, n = re.subn(r'<div class="wiapy"><button type="button" class="btn" id="quero".*?</button></div>\s*<p[^>]*><button type="button" class="recusar" id="recusar".*?</button></p>', lambda m: WIDGET, h, flags=re.S)
        if n != 1: erros.append('%s: botões do upsell (%d)' % (rel, n))
        # o clique é da Hotmart: sai o código dos botões da KashPay, ficam os preços na tela
        h, n = re.subn(r"\n  // KashPay one-click.*?\n\}\)\(\);", '\n})();', h, count=1, flags=re.S)
        if n != 1: erros.append('%s: script dos botões (%d)' % (rel, n))
        h = re.sub(r',\s*"kashpay": "https://checkout\.kashpay\.com/u/[0-9a-f]{16}"', '', h)
        # o quadro da Hotmart tem no mínimo 320px: em celular estreito ele fica centralizado no cartão, sem empurrar a página
        h = h.replace('</style>', '#hotmart-sales-funnel{min-width:320px;margin:14px 0 6px min(0px,calc((100% - 320px)/2))}\n</style>', 1)
        h = h.replace(' u.kashpay = v.kashpay;', '').replace('  kashpay: "",\n', '')
    if re.search(r'checkout\.kashpay|pushinpay', h): erros.append(rel + ': sobrou link da KashPay')
    if re.search(r'["\'(,\s](?:\.\./)+assets', h): erros.append(rel + ': sobrou caminho relativo')
    salvar(rel, h)

if provisorio:
    if erros: print('ATENÇÃO:'); print('\n'.join(erros)); sys.exit(1)
    print('ok: 2 landings em it/b/ (PROVISÓRIO, com os checkouts da KashPay)'); sys.exit(0)

# página de obrigado (fim do Funil de Vendas da Hotmart), no visual do downsell
base = io.open(os.path.join(B, 'collections/essential/index.html'), encoding='utf8').read()
estilo = re.search(r'<style>.*?</style>', base, re.S).group(0)
pixel = re.search(r'<meta name="viewport".*?<meta name="theme-color"[^>]*>', base, re.S).group(0)
pixel = re.sub(r'<title>.*?</title>', '<title>Grazie per il tuo acquisto | VESPRO™</title>', pixel)
salvar('grazie/index.html', '''<!doctype html>
<html lang="it-IT">
<head>
<meta charset="UTF-8">
%s
%s
</head>
<body>
<main class="wrap">
  <section class="hero topo">
    <img class="logo" src="/assets/logo/vespro-logo-240.webp" alt="VESPRO" width="240" height="212">
    <h1>Grazie, i tuoi sfondi <span class="serif">sono pronti</span></h1>
    <p class="lead">Entra nell’area membri con la stessa email che hai usato per l’acquisto. Trovi lì tutte le tue collezioni, da scaricare quando vuoi.</p>
    <a class="btn btn-topo" style="display:block;max-width:420px;margin-left:auto;margin-right:auto" href="https://members.vesprowallpapers.com/">APRO L’AREA MEMBRI</a>
    <div class="ok">
      <b>Non vedi ancora la tua collezione?</b>
      <span>L’accesso può richiedere qualche minuto dopo il pagamento. Se hai pagato con PayPal, controlla di entrare con l’email scritta nel checkout, non con quella di PayPal. Per qualsiasi dubbio scrivici: <a href="mailto:support@vesprowallpapers.com" style="color:inherit;text-decoration:underline">support@vesprowallpapers.com</a>.</span>
    </div>
  </section>
</main>
<footer>VESPRO™ · tutti i diritti riservati</footer>
</body>
</html>
''' % (pixel, estilo))

if erros: print('ATENÇÃO:'); print('\n'.join(erros)); sys.exit(1)
print('ok: %d páginas em it/b/' % (len(PAGINAS) + 1) + (' (RASCUNHO: faltam %d links; widget %s)' % (len(faltam), 'ok' if WIDGET_CONFERIDO else 'a conferir') if rascunho else ''))
