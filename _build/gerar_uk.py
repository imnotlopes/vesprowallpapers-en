# Gera as páginas do Reino Unido (uk.vesprowallpapers.com, libras, inglês britânico) a partir das páginas dos EUA.
# Uso, dentro de "SITES\landing Impasto inglês":   python _build/gerar_uk.py
# Rode DEPOIS de gerar.py, gerar_movies.py e gerar_upsells.py (ele lê index.html, movies/, complete-archive/ e collections/).
#
# Grava tudo em uk/ (mesma estrutura de pastas). As imagens não são copiadas: na Vercel, o projeto vesprowallpapers-uk
# roda _build/vercel_uk.sh, que junta uk/ + assets/ + favicon.ico na pasta _uk_public (é ela que vai ao ar).
# Os preços são os MESMOS números dos EUA, em libras (decisão do dono em 07/12/2026): só troca $ por £.
# Se algum trecho esperado não aparecer numa página, o gerador para e mostra qual foi.
import io, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SAIDA = os.path.join(RAIZ, 'uk')

CONFIG = {
    'site_us': 'https://us.vesprowallpapers.com',
    'site_uk': 'https://uk.vesprowallpapers.com',
    # pixel das campanhas e dos checkouts da KashPay (VESPRO Brasil). O pixel US não entra no uk.
    'pixel_us_landing': '1781303226340709,1665089428567245',
    'pixel_us_upsell': '1665089428567245',
    'pixel_uk': '1781303226340709',
}

# checkouts da KashPay: EUA (dólar) -> Reino Unido (libra)
CHECKOUTS = {
    'checkout-1795570185385': 'checkout-1796621425064',  # Essential Collection £9.90
    'checkout-1795570288307': 'checkout-1796621527624',  # Complete Collection £19.90
    'checkout-1795570323983': 'checkout-1796621611722',  # Complete Collection (Special Offer) £14.90
    'checkout-1795933354629': 'checkout-1796621764075',  # Movies Collection £9.90
    'checkout-1795933440553': 'checkout-1796622009539',  # Movies + Signature Collection £19.90
    'checkout-1795933478407': 'checkout-1796622032835',  # Movies + Signature Collection (Special Offer) £14.90
}

# links das etapas dos funis de upsell/downsell (Upsells > funil > etapa > "Código dos botões"): EUA -> Reino Unido
ETAPAS = {
    # upsell Complete Archive
    'd3ef68dd5f9ebc79': '43a36b8f1eff0e3c',  # Essential -> /complete-archive/essential/ £34.90
    '8a46e134384515b7': '534d18a72339fa54',  # Special Offer -> /complete-archive/complete-offer/ £29.90
    '782a0c105804ba13': 'a2fae84c7b2fe87c',  # Complete -> /complete-archive/complete/ £25.90
    '038e14956d005393': '827ed85ebb9f3888',  # Movies -> /complete-archive/movies/ £34.90
    '590dd2d533ffd51f': '61d6d4d327863408',  # Movies + Signature -> /complete-archive/movies-signature/ £25.90
    '1a1a61b6bbf4faf1': 'e48185db8353abef',  # Movies + Signature (Special Offer) -> /complete-archive/movies-signature-offer/ £29.90
    # downsell Collections + 200 Exclusives
    'fea9359a86910134': 'af91aaaeaab8ac27',  # Essential -> /collections/essential/ £19.90
    '22b7993b95e9b0db': '62249b14d1ad6dbf',  # Special Offer -> /collections/complete-offer/ £16.90
    '42db9a4ff57a6322': '7395ea3b70dd5f71',  # Complete -> /collections/complete/ £14.90
    '63c3c9438945c877': '9380c72622161cda',  # Movies -> /collections/movies/ £19.90
    'c5f05ab18b2fc9e6': '5b0f9c9a2bb157c2',  # Movies + Signature -> /collections/movies-signature/ £14.90
    '4d5127668f456d84': 'a9e26f65305c6fe9',  # Movies + Signature (Special Offer) -> /collections/movies-signature-offer/ £16.90
}

# inglês americano -> britânico (só texto visível; nomes de produto como "VESPRO Movies" ficam iguais)
BRITANICO = [
    (r'\bcolors\b', 'colours'), (r'\bColors\b', 'Colours'),
    (r'\bcolor\b', 'colour'), (r'\bColor\b', 'Colour'),
    (r'\bfavorites\b', 'favourites'), (r'\bfavorite\b', 'favourite'), (r'\bFavorite', 'Favourite'),
    (r'\bmovie artworks\b', 'film artworks'),
    (r'\bmovie wallpapers\b', 'film wallpapers'),
    (r'\bMovie Wallpapers\b', 'Film Wallpapers'),
    (r'\b(\d+) cents\b', r'\1p'),
]

PAGINAS = ['index.html', 'movies/index.html', 'complete-archive/index.html', 'collections/index.html']
for pasta in ('complete-archive', 'collections'):
    for v in ('essential', 'complete-offer', 'complete', 'movies', 'movies-signature', 'movies-signature-offer'):
        PAGINAS.append('%s/%s/index.html' % (pasta, v))

faltando = [k for k, v in list(CHECKOUTS.items()) + list(ETAPAS.items()) if not v]
if faltando and '--rascunho' not in sys.argv:
    sys.exit('Faltam links do Reino Unido em CHECKOUTS/ETAPAS: ' + ', '.join(faltando) + '\n(use --rascunho para gerar mesmo assim)')

def texto_visivel(html, fn):
    """aplica fn só no texto fora de <script>, <style> e das tags"""
    partes = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', html, flags=re.S | re.I)
    return ''.join(p if (i % 2) else fn(p) for i, p in enumerate(partes))

def britanico(txt):
    for de, para in BRITANICO:
        txt = re.sub(de, para, txt)
    return txt

erros = []
for rel in PAGINAS:
    origem = os.path.join(RAIZ, rel)
    html = io.open(origem, encoding='utf8').read()
    antes = html

    def troca(de, para, regex=False, obrigatorio=True):
        global html
        if regex:
            novo, n = re.subn(de, para, html)
        else:
            n = html.count(de); novo = html.replace(de, para)
        if obrigatorio and not n:
            erros.append('%s: não achei %r' % (rel, de[:80]))
        html = novo

    # idioma e endereço
    troca('<html lang="en"', '<html lang="en-GB"')
    troca(CONFIG['site_us'], CONFIG['site_uk'], obrigatorio=False)
    # pixel e Clarity
    if CONFIG['pixel_us_landing'] in html:
        troca(CONFIG['pixel_us_landing'], CONFIG['pixel_uk'])
    else:
        troca('"' + CONFIG['pixel_us_upsell'] + '"', '"' + CONFIG['pixel_uk'] + '"', obrigatorio=False)
    troca("clarity('set', 'funil', 'en')", "clarity('set', 'funil', 'uk')", obrigatorio=False)
    # moeda: eventos do pixel e preços na tela
    troca(r"currency(\s*:\s*)(['\"])USD\2", r"currency\1\2GBP\2", regex=True, obrigatorio=False)
    troca(r'\$(?=\s?\d)', '£', regex=True, obrigatorio=False)
    troca(r'\$(?=<span data-)', '£', regex=True, obrigatorio=False)
    troca(r'(?<=>)\$(?=<)', '£', regex=True, obrigatorio=False)  # ex.: <small>$</small> do preço do upsell
    # checkouts e etapas da KashPay
    for us, uk in CHECKOUTS.items():
        if uk: troca(us, uk, obrigatorio=False)
    for us, uk in ETAPAS.items():
        if uk: troca('/u/' + us, '/u/' + uk, obrigatorio=False)
    # inglês britânico no texto visível
    html = texto_visivel(html, britanico)
    # o que não pode sobrar
    for resto in ['us.vesprowallpapers', "'USD'", '"USD"'] + list(CHECKOUTS) + ['/u/' + k for k in ETAPAS]:
        if resto in html and not (resto in CHECKOUTS and not CHECKOUTS[resto]) and not (resto.startswith('/u/') and not ETAPAS[resto[3:]]):
            erros.append('%s: sobrou %s' % (rel, resto))
    if re.search(r'\$\s?\d', texto_visivel(html, lambda s: s) and re.sub(r'<script\b.*?</script>|<style\b.*?</style>', '', html, flags=re.S)):
        erros.append('%s: sobrou preço em dólar' % rel)
    if re.search(r'>\s*\$\s*<', re.sub(r'<script\b.*?</script>|<style\b.*?</style>', '', html, flags=re.S)):
        erros.append('%s: sobrou símbolo de dólar sozinho' % rel)
    html = html.replace('<!-- GERADO por', '<!-- UK: gerado por _build/gerar_uk.py a partir da página dos EUA. GERADO por', 1)

    destino = os.path.join(SAIDA, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    io.open(destino, 'w', encoding='utf8', newline='').write(html)

if erros:
    print('ATENÇÃO:'); print('\n'.join(erros)); sys.exit(1)
print('ok: %d páginas em uk/' % len(PAGINAS) + (' (RASCUNHO: faltam %d links)' % len(faltando) if faltando else ''))
