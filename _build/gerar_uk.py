# Gera as páginas do Reino Unido (uk.vesprowallpapers.com, libras, inglês britânico) a partir das páginas dos EUA.
# Uso, dentro de "SITES\landing Impasto inglês":   python _build/gerar_uk.py
# Rode DEPOIS de gerar.py, gerar_movies.py e gerar_upsells.py (ele lê index.html, movies/, complete-archive/ e collections/).
#
# Grava tudo em uk/ (mesma estrutura de pastas). As imagens não são copiadas: na Vercel, o projeto vesprowallpapers-uk
# roda _build/vercel_uk.sh, que junta uk/ + assets/ + favicon.ico na pasta _uk_public (é ela que vai ao ar).
# Os preços são os MESMOS números dos EUA, em libras (decisão do dono em 07/12/2026): só troca $ por £.
# Se algum trecho esperado não aparecer numa página, o gerador para e mostra qual foi.
import io, os, re, sys
from moeda_us import sem_us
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
    'checkout-1795570185385': 'checkout-1796918585840',  # Essential Collection £7.90
    'checkout-1795570288307': 'checkout-1796918671434',  # Complete Collection £15.90
    'checkout-1795570323983': 'checkout-1796918694478',  # Complete Collection (Special Offer) £11.90
    'checkout-1795933354629': 'checkout-1796918793973',  # Movies Collection £7.90
    'checkout-1795933440553': 'checkout-1796918810613',  # Movies + Signature Collection £15.90
    'checkout-1795933478407': 'checkout-1796918826855',  # Movies + Signature Collection (Special Offer) £11.90
}

# links das etapas dos funis de upsell/downsell (Upsells > funil > etapa > "Código dos botões"): EUA -> Reino Unido
ETAPAS = {
    # upsell Complete Archive
    'd3ef68dd5f9ebc79': '43a36b8f1eff0e3c',  # Essential -> /complete-archive/essential/ £27.90
    '8a46e134384515b7': '534d18a72339fa54',  # Special Offer -> /complete-archive/complete-offer/ £23.90
    '782a0c105804ba13': 'a2fae84c7b2fe87c',  # Complete -> /complete-archive/complete/ £19.90
    '038e14956d005393': '827ed85ebb9f3888',  # Movies -> /complete-archive/movies/ £27.90
    '590dd2d533ffd51f': '61d6d4d327863408',  # Movies + Signature -> /complete-archive/movies-signature/ £19.90
    '1a1a61b6bbf4faf1': 'e48185db8353abef',  # Movies + Signature (Special Offer) -> /complete-archive/movies-signature-offer/ £23.90
    # downsell Collections + 200 Exclusives
    'fea9359a86910134': 'af91aaaeaab8ac27',  # Essential -> /collections/essential/ £15.90
    '22b7993b95e9b0db': '62249b14d1ad6dbf',  # Special Offer -> /collections/complete-offer/ £12.90
    '42db9a4ff57a6322': '7395ea3b70dd5f71',  # Complete -> /collections/complete/ £11.90
    '63c3c9438945c877': '9380c72622161cda',  # Movies -> /collections/movies/ £15.90
    'c5f05ab18b2fc9e6': '5b0f9c9a2bb157c2',  # Movies + Signature -> /collections/movies-signature/ £11.90
    '4d5127668f456d84': 'a9e26f65305c6fe9',  # Movies + Signature (Special Offer) -> /collections/movies-signature-offer/ £12.90
}

# preço dos EUA -> preço do Reino Unido (troca numa passada só; vale para texto, data-value, pixel e VERSOES)
PRECOS = {
    '9.90': '7.90',    # Essential, Movies
    '19.90': '15.90',  # Complete, Movies + Signature, downsell Essential/Movies
    '14.90': '11.90',  # pop-up, Movies + Signature (Special Offer), downsell Complete/Movies + Signature
    '4.90': '3.90',    # bumps
    '12.90': '9.90',   # combo 3 em 1
    '7.90': '5.90',    # bundle Shadows + Sporting
    '34.90': '27.90', '29.90': '23.90', '25.90': '19.90',  # upsell Archive
    '16.90': '12.90',  # downsell dos pop-ups
    '44.80': '35.80', '45.80': '35.80',  # total pago + upsell
    '49.60': '39.60',  # "bought separately" do downsell (15.90 + 3 x 7.90)
}
# textos que dependem do preço (diferença do pop-up e preço por wallpaper)
TEXTOS_PRECO = [
    ('£5 more', '£4 more'),
    ('less than 14 cents per wallpaper', 'less than 11 cents per wallpaper'),  # 15.90 / 150 (vira "11p" no britânico)
    ('less than 9 cents per wallpaper', 'less than 7 cents per wallpaper'),    # 15.90 / 230
    ('Less than 18 cents per wallpaper', 'Less than 15 cents per wallpaper'),  # upsell 27.90 (nos EUA 34.90 = menos de 18 cents)
]

# inglês americano -> britânico (só texto visível; nomes de produto como "VESPRO Movies" ficam iguais)
BRITANICO = [
    (r'\bcolors\b', 'colours'), (r'\bColors\b', 'Colours'),
    (r'\bcolor\b', 'colour'), (r'\bColor\b', 'Colour'),
    (r'\bfavorites\b', 'favourites'), (r'\bfavorite\b', 'favourite'), (r'\bFavorite', 'Favourite'),
    (r'\bmovie artworks\b', 'film artworks'),
    (r'\bmovie wallpapers\b', 'film wallpapers'),
    (r'\bMovie Wallpapers\b', 'Film Wallpapers'),
    (r'\b(\d+) cents\b', r'\1p'),
    (r'\bJanuary 5\b', '5 January'),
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
    html = sem_us(io.open(origem, encoding='utf8').read())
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
    # preços do Reino Unido (10/12/2026, pedido do dono: "igual aos EUA em valor", não os mesmos números)
    html = re.sub(r'(?<![\d.])(\d{1,2}\.\d0)(?!\d)', lambda m: PRECOS.get(m.group(1), m.group(1)), html)
    for de, para in TEXTOS_PRECO:
        troca(de, para, obrigatorio=False)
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
