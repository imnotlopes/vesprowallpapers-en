# Gera as páginas dos EMIRADOS ÁRABES (ae.vesprowallpapers.com, inglês britânico) a partir das páginas dos EUA.
# Uso, dentro de "SITES\landing Impasto inglês":   python _build/gerar_ae.py
# Rode DEPOIS de gerar.py (ele lê index.html).
#
# Decisão do dono em 14/12/2026: a KashPay não tem dirham, então os Emirados pagam em DÓLAR, com os MESMOS checkouts
# e o mesmo preço dos EUA (o premium em AED fica para um segundo teste, depois que a KashPay liberar ofertas novas).
# Por isso só as landings são geradas: depois da compra, o funil da KashPay leva para o upsell e o downsell dos EUA.
# Na tela o preço aparece como US$ e, embaixo, o valor aproximado em dirham (o dirham é preso ao dólar: 1 USD = 3.6725 AED).
#
# Grava em ae/. As imagens não são copiadas: na Vercel, o projeto vesprowallpapers-ae roda os passos de
# _build/vercel_ae.sh, que junta ae/ + assets/ + favicon.ico na pasta _ae_public (é ela que vai ao ar).
# Se algum trecho esperado não aparecer numa página, o gerador para e mostra qual foi.
import io, os, re, sys
from moeda_us import sem_us
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SAIDA = os.path.join(RAIZ, 'ae')

CONFIG = {
    'site_us': 'https://us.vesprowallpapers.com',
    'site_ae': 'https://ae.vesprowallpapers.com',
    # pixel das campanhas e dos checkouts da KashPay (VESPRO Brasil). O pixel US não entra no ae.
    'pixel_us_landing': '1781303226340709,1665089428567245',
    'pixel_ae': '1781303226340709',
}
AED_POR_USD = 3.6725

def aed(usd):
    return 'AED %d' % round(float(usd) * AED_POR_USD)

# inglês americano -> britânico (só texto visível). Contrações NÃO entram até o dono aprovar.
BRITANICO = [
    (r'\bcolors\b', 'colours'), (r'\bColors\b', 'Colours'),
    (r'\bcolor\b', 'colour'), (r'\bColor\b', 'Colour'),
    (r'\bfavorites\b', 'favourites'), (r'\bfavorite\b', 'favourite'), (r'\bFavorite', 'Favourite'),
    (r'\b(personali|customi|organi|reali|recogni|optimi)z', r'\1s'),
    (r'\bcenter\b', 'centre'), (r'\bgray\b', 'grey'),
]

# Só a landing principal. A de filmes (movies/) NÃO vai para os Emirados: tem bebida na mesa, cassino,
# laboratório de droga (Breaking Bad) e cigarro em várias artes, tudo da lista do que evitar no Golfo.
PAGINAS = ['index.html']

# artes trocadas pela lista de cuidados do Golfo (revisão de 14/12/2026): mulher de ombro/costas de fora,
# casal abraçado de maiô e brinde de champanhe saem; entram cavalos (cavalo árabe e corrida são paixão local).
# Troca em todos os tamanhos (raiz, 340, 400, 800, mini, thumb).
TROCA_ARTES = {
    'desktop': {'30': '14',   # casal brindando no Empire State (vestido de costas de fora) -> manada de cavalos
                '03': '11'},  # casal abraçado no barco (roupa de banho) -> jóquei na corrida
    'celular': {'19': '13'},  # casal brindando no Empire State (celular) -> manada de cavalos
}

def texto_visivel(html, fn):
    """aplica fn só no texto fora de <script>, <style> e das tags"""
    partes = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', html, flags=re.S | re.I)
    return ''.join(p if (i % 2) else fn(p) for i, p in enumerate(partes))

def britanico(txt):
    for de, para in BRITANICO:
        txt = re.sub(de, para, txt)
    return txt

def sem_script(html):
    return re.sub(r'<script\b.*?</script>|<style\b.*?</style>', '', html, flags=re.S | re.I)

erros = []
for rel in PAGINAS:
    html = sem_us(io.open(os.path.join(RAIZ, rel), encoding='utf8').read())

    def troca(de, para, regex=False, obrigatorio=True):
        global html
        if regex:
            novo, n = re.subn(de, para, html)
        else:
            n = html.count(de); novo = html.replace(de, para)
        if obrigatorio and not n:
            erros.append('%s: não achei %r' % (rel, de[:80]))
        html = novo

    # idioma, endereço, pixel e Clarity
    troca('<html lang="en"', '<html lang="en-AE"')
    troca(CONFIG['site_us'], CONFIG['site_ae'], obrigatorio=False)
    troca(CONFIG['pixel_us_landing'], CONFIG['pixel_ae'])
    troca(r"clarity\('set', 'funil', '(en|movies)'\)", lambda m: "clarity('set', 'funil', '%s')" % ('ae' if m.group(1) == 'en' else 'ae-movies'), regex=True)

    # artes trocadas (uma passada só, para uma troca não pegar a outra)
    for tipo, mapa in TROCA_ARTES.items():
        rx = r'(assets/%s/(?:[a-z0-9]+/)?)(%s)(\.webp)' % (tipo, '|'.join(mapa))
        html, n = re.subn(rx, lambda m: m.group(1) + mapa[m.group(2)] + m.group(3), html)
        if not n:
            erros.append('%s: não achei as artes %s para trocar' % (rel, tipo))

    # valor em dirham embaixo dos preços dos cards
    troca(r'(<p class="text-4xl font-medium tracking-\[-1px\] mt-5">\$(\d+\.\d\d)</p>)',
          lambda m: m.group(1) + '\n      <p class="text-xs text-muted-foreground mt-1">about %s, charged in US dollars</p>' % aed(m.group(2)),
          regex=True)
    troca(r'(<p class="text-6xl font-medium tracking-\[-2px\]">\$(\d+\.\d\d)</p>)',
          lambda m: m.group(1) + '\n            <p class="text-xs text-muted-foreground mt-1">about %s, charged in US dollars</p>' % aed(m.group(2)),
          regex=True)
    # pop-up: "Today, $14.90" -> "Today, US$14.90 (about AED 55)"
    troca(r'Today, \$(\d+\.\d\d)</p>', lambda m: 'Today, US$%s (about %s)</p>' % (m.group(1), aed(m.group(1))), regex=True)

    # todo "$" visível vira "US$" (o comprador dos Emirados precisa ver que não é dirham)
    html = texto_visivel(html, lambda s: re.sub(r'(?<![A-Z])\$(?=\d)', 'US$', s))
    # nos preços grandes dos cards, o "US" fica pequeno ao lado do "$" (inteiro, "US$19.90" estoura o card em tela média)
    troca(r'(<p class="text-(?:4|6)xl font-medium tracking-\[-[12]px\][^"]*">)US\$',
          r'\1<span style="font-size:.4em;letter-spacing:0;vertical-align:.95em;margin-right:.12em">US</span>$', regex=True)
    # inglês britânico no texto visível
    html = texto_visivel(html, britanico)

    # o que não pode sobrar
    if 'us.vesprowallpapers' in html:
        erros.append('%s: sobrou us.vesprowallpapers' % rel)
    if re.search(r'(?<!US)(?<!US</span>)\$\d', sem_script(html)):
        erros.append('%s: sobrou preço com "$" sem US' % rel)
    for tipo, mapa in TROCA_ARTES.items():
        for velho in mapa:
            if re.search(r'assets/%s/(?:[a-z0-9]+/)?%s\.webp' % (tipo, velho), html):
                erros.append('%s: sobrou a arte %s %s' % (rel, tipo, velho))
    if '1665089428567245' in html:
        erros.append('%s: sobrou o pixel US' % rel)
    html = html.replace('<!-- GERADO por', '<!-- AE: gerado por _build/gerar_ae.py a partir da página dos EUA. GERADO por', 1)

    destino = os.path.join(SAIDA, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    io.open(destino, 'w', encoding='utf8', newline='').write(html)

if erros:
    print('ATENÇÃO:'); print('\n'.join(erros)); sys.exit(1)
print('ok: %d páginas em ae/ (checkouts e preço dos EUA, em dólar)' % len(PAGINAS))
