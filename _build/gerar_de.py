# Gera as páginas da Alemanha (de.vesprowallpapers.com, euro, em alemão) a partir das páginas dos EUA.
# Uso, dentro de "SITES\landing Impasto inglês":   python _build/gerar_de.py   (--rascunho enquanto faltar link da KashPay)
# Rode DEPOIS de gerar.py, gerar_movies.py e gerar_upsells.py (ele lê index.html, movies/, complete-archive/ e collections/).
#
# Grava tudo em de/ (mesma estrutura de pastas). Na Vercel, o projeto vesprowallpapers-de junta de/ + assets/ + favicon.ico
# na pasta _de_public (passos em _build/vercel_de.sh).
# Preços: em 07/12/2026 eram os mesmos números dos EUA em euro; em 11/12/2026 o dono baixou para os mesmos números do
# Reino Unido (7,90 € / 15,90 € / 11,90 €), ver PRECOS. Formato alemão (7,90 €).
# Tradução: _build/textos_de.py (inglês da página dos EUA -> alemão). Se a página dos EUA ganhar um texto novo,
# o gerador para e lista o que falta traduzir. Não editar de/ à mão.
import io, os, re, sys
from moeda_us import sem_us
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SAIDA = os.path.join(RAIZ, 'de')
sys.path.insert(0, AQUI)
from textos_de import TEXTOS, ATRIBUTOS, FRASE_ANIMADA, MANTER

CONFIG = {
    'site_us': 'https://us.vesprowallpapers.com',
    'site_de': 'https://de.vesprowallpapers.com',
    # pixel das campanhas e dos checkouts da KashPay (VESPRO Brasil). O pixel US não entra no de.
    'pixel_us_landing': '1781303226340709,1665089428567245',
    'pixel_us_upsell': '1665089428567245',
    'pixel_de': '1781303226340709',
}

# checkouts da KashPay: EUA (dólar) -> Alemanha (euro). Preencher ao criar os produtos " · DE".
CHECKOUTS = {
    'checkout-1795570185385': 'checkout-1797006469439',  # Essential Collection 7,90 €
    'checkout-1795570288307': 'checkout-1797006497168',  # Complete Collection 15,90 €
    'checkout-1795570323983': 'checkout-1797006511662',  # Complete Collection (Special Offer) 11,90 €
    'checkout-1795933354629': 'checkout-1797006525704',  # Movies Collection 7,90 €
    'checkout-1795933440553': 'checkout-1797006540523',  # Movies + Signature Collection 15,90 €
    'checkout-1795933478407': 'checkout-1797006555684',  # Movies + Signature Collection (Special Offer) 11,90 €
}

# links das etapas dos funis de upsell/downsell: EUA -> Alemanha
ETAPAS = {
    # upsell Complete Archive
    'd3ef68dd5f9ebc79': 'dc63b962d2882d32',  # Essential -> /complete-archive/essential/ 27,90 €
    '8a46e134384515b7': '1c144180a9c5daef',  # Special Offer -> /complete-archive/complete-offer/ 23,90 €
    '782a0c105804ba13': '95ef1c436b3f6fb7',  # Complete -> /complete-archive/complete/ 19,90 €
    '038e14956d005393': '1e7eac8a83f97221',  # Movies -> /complete-archive/movies/ 27,90 €
    '590dd2d533ffd51f': 'dd10c833c7d38e47',  # Movies + Signature -> /complete-archive/movies-signature/ 19,90 €
    '1a1a61b6bbf4faf1': '3746b4bbde9445ec',  # Movies + Signature (Special Offer) -> /complete-archive/movies-signature-offer/ 23,90 €
    # downsell Collections + 200 Exclusives
    'fea9359a86910134': '637604770304e688',  # Essential -> /collections/essential/ 15,90 €
    '22b7993b95e9b0db': 'd5aaec2978e68ad2',  # Special Offer -> /collections/complete-offer/ 12,90 €
    '42db9a4ff57a6322': 'a4fcb858de8d69e5',  # Complete -> /collections/complete/ 11,90 €
    '63c3c9438945c877': '1a9da423b101a89e',  # Movies -> /collections/movies/ 15,90 €
    'c5f05ab18b2fc9e6': '72bb9abef35e834c',  # Movies + Signature -> /collections/movies-signature/ 11,90 €
    '4d5127668f456d84': '5e72c5a623d57aa3',  # Movies + Signature (Special Offer) -> /collections/movies-signature-offer/ 12,90 €
}

# preço dos EUA -> preço da Alemanha (11/12/2026: "o mesmo do reino unido"). Roda no HTML dos EUA, antes da troca para euro.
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
# textos em alemão que dependem do preço (diferença do pop-up e preço por wallpaper). Rodam depois da tradução.
TEXTOS_PRECO = [
    ('5 € mehr', '4 € mehr'),
    ('weniger als 14 Cent pro Wallpaper', 'weniger als 11 Cent pro Wallpaper'),  # 15,90 / 150
    ('weniger als 9 Cent pro Wallpaper', 'weniger als 7 Cent pro Wallpaper'),    # 15,90 / 230
    ('Weniger als 18 Cent pro Wallpaper', 'Weniger als 15 Cent pro Wallpaper'),  # upsell 27,90
]

PAGINAS = ['index.html', 'movies/index.html', 'complete-archive/index.html', 'collections/index.html']
for pasta in ('complete-archive', 'collections'):
    for v in ('essential', 'complete-offer', 'complete', 'movies', 'movies-signature', 'movies-signature-offer'):
        PAGINAS.append('%s/%s/index.html' % (pasta, v))

faltando = [k for k, v in list(CHECKOUTS.items()) + list(ETAPAS.items()) if not v]
if faltando and '--rascunho' not in sys.argv:
    sys.exit('Faltam links da Alemanha em CHECKOUTS/ETAPAS: ' + ', '.join(faltando) + '\n(use --rascunho para gerar mesmo assim)')

# o que já está em alemão (as palavras da frase animada, refeitas antes) não volta a ser conferido
PRONTO = set(w for f in FRASE_ANIMADA for w in f.replace('|', ' ').split())

SEPARA = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)', re.S | re.I)
ESPACO = re.compile(r'\s+')

def euro(num):
    return num.replace('.', ',')

def precos(html):
    """dólar -> euro no formato alemão, fora dos scripts"""
    def fn(parte):
        if parte.startswith('<script') or parte.startswith('<style'):
            return parte
        # <small>$</small><span data-preco>34.90</span>  ->  <span data-preco>34,90</span><small> €</small>
        parte = re.sub(r'<small>\$</small>(<span data-[^>]*>)([\d.]*)(</span>)', lambda m: m.group(1) + euro(m.group(2)) + m.group(3) + '<small> €</small>', parte)
        # $<span data-cr="total">45.80</span>  ->  <span data-cr="total">45,80</span> €
        parte = re.sub(r'\$(<span data-[^>]*>)([\d.]*)(</span>)', lambda m: m.group(1) + euro(m.group(2)) + m.group(3) + ' €', parte)
        # $19.90 -> 19,90 €   $5 -> 5 €
        parte = re.sub(r'\$(\d+)\.(\d\d)\b', r'\1,\2 €', parte)
        parte = re.sub(r'\$(\d+)\b', r'\1 €', parte)
        return parte
    # a troca precisa ver as tags juntas (o $ fica fora do <span>), então roda nos pedaços entre scripts
    blocos = re.split(r'(<script\b.*?</script>|<style\b.*?</style>)', html, flags=re.S | re.I)
    return ''.join(b if i % 2 else fn(b) for i, b in enumerate(blocos))

def traduz_texto(rel, html, faltas):
    partes = SEPARA.split(html)
    for i in range(0, len(partes), 2):
        t = partes[i]
        chave = ESPACO.sub(' ', t).strip()
        if not chave or not re.search(r'[A-Za-z]', chave) or chave in MANTER or chave in PRONTO:
            continue
        if chave in TEXTOS:
            ini = t[:len(t) - len(t.lstrip())]; fim = t[len(t.rstrip()):]
            partes[i] = ini + TEXTOS[chave] + fim
        else:
            faltas.setdefault(chave, set()).add(rel)
    return ''.join(partes)

def traduz_atributos(rel, html, faltas):
    def fn(m):
        nome, valor = m.group(1), m.group(2)
        if not re.search(r'[A-Za-z]', valor) or valor in MANTER or re.match(r'^(https?:|#|width=|noindex|summary_|website$)', valor):
            return m.group(0)
        if valor in ATRIBUTOS:
            return '%s="%s"' % (nome, ATRIBUTOS[valor])
        faltas.setdefault('@' + valor, set()).add(rel)
        return m.group(0)
    partes = SEPARA.split(html)
    for i in range(1, len(partes), 2):
        p = partes[i]
        if p.startswith('<script') or p.startswith('<style') or p.startswith('<!--'):
            continue
        partes[i] = re.sub(r'\b(alt|title|placeholder|aria-label|content)="([^"]*)"', fn, p)
    return ''.join(partes)

def frase_animada(html):
    """os parágrafos do data-word-reveal têm uma palavra por <span>: refaz cada um com as palavras em alemão
    (FRASE_ANIMADA tem um item por parágrafo; '|' marca o <br>)"""
    ini = html.find('<div class="text-center" data-word-reveal>')
    if ini < 0:
        return html, False
    fim = html.find('</div>', ini)
    bloco = html[ini:fim]
    pars = re.findall(r'(<p[^>]*>)(.*?)(</p>)', bloco, re.S)
    if len(pars) != len(FRASE_ANIMADA):
        return html, False
    novo = bloco
    for (abre, dentro, fecha), frase in zip(pars, FRASE_ANIMADA):
        modelo = re.search(r'<span class="inline-block mr-\[0\.28em\]"[^>]*>', dentro).group(0)
        linhas = [''.join(modelo + w + '</span>' for w in parte.split()) for parte in frase.split('|')]
        novo = novo.replace(abre + dentro + fecha, abre + '<br>'.join(linhas) + fecha, 1)
    return html[:ini] + novo + html[fim:], True

# textos dentro dos scripts (botão e configuração das páginas de upsell/downsell)
SCRIPTS = [
    ("quero.textContent='Processing...'", "quero.textContent='Wird verarbeitet...'"),
    ("e.textContent=u.preco;", "e.textContent=String(u.preco).replace('.',',');"),
    ("e.textContent=u.precoAntes;", "e.textContent=String(u.precoAntes).replace('.',',');"),
    ("e.textContent=u.credito[e.getAttribute('data-cr')];", "e.textContent=String(u.credito[e.getAttribute('data-cr')]).replace(/^(\\d+)\\.(\\d\\d)$/,'$1,$2');"),
    ('"comprou": "Essential Collection"', '"comprou": "Essential Collection"'),
]

erros, faltas = [], {}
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

    troca('<html lang="en"', '<html lang="de"')
    troca(CONFIG['site_us'], CONFIG['site_de'], obrigatorio=False)
    if CONFIG['pixel_us_landing'] in html:
        troca(CONFIG['pixel_us_landing'], CONFIG['pixel_de'])
    else:
        troca('"' + CONFIG['pixel_us_upsell'] + '"', '"' + CONFIG['pixel_de'] + '"', obrigatorio=False)
    troca("clarity('set', 'funil', 'en')", "clarity('set', 'funil', 'de')", obrigatorio=False)
    troca(r"currency(\s*:\s*)(['\"])USD\2", r"currency\1\2EUR\2", regex=True, obrigatorio=False)
    troca("og:locale\" content=\"en_US\"", "og:locale\" content=\"de_DE\"", obrigatorio=False)
    for de, para in SCRIPTS:
        troca(de, para, obrigatorio=False)
    html = re.sub(r'(?<![\d.])(\d{1,2}\.\d0)(?!\d)', lambda m: PRECOS.get(m.group(1), m.group(1)), html)
    for us, de_ in CHECKOUTS.items():
        if de_: troca(us, de_, obrigatorio=False)
    for us, de_ in ETAPAS.items():
        if de_: troca('/u/' + us, '/u/' + de_, obrigatorio=False)

    html = precos(html)
    if 'data-word-reveal' in html:
        html, ok = frase_animada(html)
        if not ok: erros.append('%s: não achei a frase animada' % rel)
    html = traduz_texto(rel, html, faltas)
    html = traduz_atributos(rel, html, faltas)
    for de, para in TEXTOS_PRECO:
        troca(de, para, obrigatorio=False)

    for resto in ['us.vesprowallpapers', "'USD'", '"USD"']:
        if resto in html: erros.append('%s: sobrou %s' % (rel, resto))
    for k, v in list(CHECKOUTS.items()) + [('/u/' + a, b) for a, b in ETAPAS.items()]:
        if v and k in html: erros.append('%s: sobrou %s' % (rel, k))
    visivel = re.sub(r'<script\b.*?</script>|<style\b.*?</style>', '', html, flags=re.S)
    if '$' in re.sub(r'<[^>]+>', '', visivel):
        erros.append('%s: sobrou símbolo de dólar' % rel)
    html = html.replace('<!-- GERADO por', '<!-- DE: gerado por _build/gerar_de.py a partir da página dos EUA. GERADO por', 1)

    # palavras mais compridas que no inglês: em celular estreito a tabela do upsell passava da borda
    if rel.startswith('complete-archive'):
        html = html.replace('</style>', '@media (max-width:380px){.tabela{font-size:12px}.tabela th,.tabela td{padding:10px 4px}.tabela th{font-size:10px;letter-spacing:0}}\n</style>', 1)
    destino = os.path.join(SAIDA, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    io.open(destino, 'w', encoding='utf8', newline='').write(html)

if faltas:
    lista = os.path.join(AQUI, 'textos_de_faltando.txt')
    io.open(lista, 'w', encoding='utf8').write('\n'.join('%s\t%s' % (k, ','.join(sorted(v))) for k, v in faltas.items()))
    erros.append('%d textos sem tradução (lista em %s)' % (len(faltas), lista))
if erros:
    print('ATENÇÃO:'); print('\n'.join(erros)); sys.exit(1)
print('ok: %d páginas em de/' % len(PAGINAS) + (' (RASCUNHO: faltam %d links)' % len(faltando) if faltando else ''))
