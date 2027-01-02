# Gera as páginas da ESPANHA (es.vesprowallpapers.com, euro, espanhol da Espanha) a partir das páginas dos EUA.
# Uso, dentro de "SITES\landing Impasto inglês":   python _build/gerar_es.py   (--rascunho enquanto faltar link da KashPay)
# Rode DEPOIS de gerar.py, gerar_movies.py e gerar_upsells.py (ele lê index.html, movies/, complete-archive/ e collections/).
#
# Copiado do gerar_de.py (14/12/2026). Grava tudo em es/. Na Vercel, o projeto vesprowallpapers-es junta es/ + assets/ +
# favicon.ico na pasta _es_public (passos em _build/vercel_es.sh).
# Preços: 4,90 € / 9,90 € / 6,90 € (escolha do dono em 18/12/2026), ver PRECOS. Formato espanhol (4,90 €). Se mudar preço,
# mudar também TEXTOS_PRECO aqui e as 4 frases com preço em textos_es.py.
# Tradução: _build/textos_es.py (inglês da página dos EUA -> espanhol da Espanha, "tú", móvil, ordenador, fondo de pantalla).
# Se a página dos EUA ganhar um texto novo, o gerador para e lista o que falta traduzir. Não editar es/ à mão.
import io, os, re, sys
from moeda_us import sem_us
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SAIDA = os.path.join(RAIZ, 'es')
sys.path.insert(0, AQUI)
from textos_es import TEXTOS, ATRIBUTOS, FRASE_ANIMADA, MANTER

CONFIG = {
    'site_us': 'https://us.vesprowallpapers.com',
    'site_es': 'https://es.vesprowallpapers.com',
    # pixel das campanhas e dos checkouts da KashPay (VESPRO Brasil). O pixel US não entra no es.
    'pixel_us_landing': '1781303226340709,1665089428567245',
    'pixel_us_upsell': '1665089428567245',
    'pixel_es': '1781303226340709',
}

# checkouts da KashPay: EUA (dólar) -> Espanha (euro). Produtos recriados em 28/12/2026 (ids em _build/es-kashpay/ids-novos.md).
CHECKOUTS = {
    'checkout-1795570185385': 'checkout-1798433586635',  # Essential Collection
    'checkout-1795570288307': 'checkout-1798434187728',  # Complete Collection
    'checkout-1795570323983': 'checkout-1798434326297',  # Complete Collection (Special Offer)
    'checkout-1795933354629': 'checkout-1798434276862',  # Movies Collection
    'checkout-1795933440553': 'checkout-1798434289923',  # Movies + Signature Collection
    'checkout-1795933478407': 'checkout-1798434301887',  # Movies + Signature Collection (Special Offer)
}

# links das etapas dos funis de upsell/downsell: EUA -> Espanha
ETAPAS = {
    # upsell Complete Archive
    'd3ef68dd5f9ebc79': '1a619cf8427aa66e',  # Essential -> /complete-archive/essential/ 15,90 €
    '8a46e134384515b7': 'eac5f374058024f0',  # Special Offer -> /complete-archive/complete-offer/ 13,90 €
    '782a0c105804ba13': '6e22e1e4c06c0712',  # Complete -> /complete-archive/complete/ 11,90 €
    '038e14956d005393': '38403dffca47a021',  # Movies -> /complete-archive/movies/ 15,90 €
    '590dd2d533ffd51f': '6fc60e130b5a8abb',  # Movies + Signature -> /complete-archive/movies-signature/ 11,90 €
    '1a1a61b6bbf4faf1': '278c78a4b303466e',  # Movies + Signature (Special Offer) -> /complete-archive/movies-signature-offer/ 13,90 €
    # downsell Collections + 200 Exclusives
    'fea9359a86910134': '7129865d3e2475fb',  # Essential -> /collections/essential/ 9,90 €
    '22b7993b95e9b0db': '1f6a0b43d2bd668c',  # Special Offer -> /collections/complete-offer/ 7,90 €
    '42db9a4ff57a6322': '1a261added55434e',  # Complete -> /collections/complete/ 6,90 €
    '63c3c9438945c877': 'a7a89239a76fe0dd',  # Movies -> /collections/movies/ 9,90 €
    'c5f05ab18b2fc9e6': '92d0b15df9e98c59',  # Movies + Signature -> /collections/movies-signature/ 6,90 €
    '4d5127668f456d84': '002099f58fbc7cc3',  # Movies + Signature (Special Offer) -> /collections/movies-signature-offer/ 7,90 €
}

# preço dos EUA -> preço da Espanha (28/12/2026: 4,90 / 9,90 / 6,90 e upsell em teste a 15,90 / 13,90 / 11,90). Roda no HTML dos EUA, antes da troca para euro.
PRECOS = {
    '9.90': '4.90',    # Essential, Movies
    '19.90': '9.90',   # Complete, Movies + Signature, downsell Essential/Movies
    '14.90': '6.90',   # pop-up, Movies + Signature (Special Offer), downsell Complete/Movies + Signature
    '4.90': '2.90',    # bumps
    '12.90': '5.90',   # combo 3 em 1
    '7.90': '3.90',    # bundle Shadows + Sporting
    '34.90': '15.90', '29.90': '13.90', '25.90': '11.90',  # upsell Archive (antes do teste: 17,90 / 14,90 / 12,90)
    '16.90': '7.90',   # downsell dos pop-ups
    '44.80': '20.80', '45.80': '21.80',  # total pago + upsell
    '49.60': '24.60',  # "bought separately" do downsell (9.90 + 3 x 4.90)
}
# textos em espanhol que dependem do preço (diferença do pop-up e preço por wallpaper). Rodam depois da tradução.
TEXTOS_PRECO = [
    ('5 € más', '2 € más'),                                                                 # pop-up 6,90 - Essential 4,90
    ('menos de 14 céntimos por fondo de pantalla', 'menos de 7 céntimos por fondo de pantalla'),  # 9,90 / 150
    ('menos de 9 céntimos por fondo de pantalla', 'menos de 5 céntimos por fondo de pantalla'),    # 9,90 / 230
    ('Menos de 18 céntimos por fondo de pantalla', 'Menos de 9 céntimos por fondo de pantalla'),  # upsell 15,90
]

PAGINAS = ['index.html', 'movies/index.html', 'complete-archive/index.html', 'collections/index.html']
for pasta in ('complete-archive', 'collections'):
    for v in ('essential', 'complete-offer', 'complete', 'movies', 'movies-signature', 'movies-signature-offer'):
        PAGINAS.append('%s/%s/index.html' % (pasta, v))

faltando = [k for k, v in list(CHECKOUTS.items()) + list(ETAPAS.items()) if not v]
if faltando and '--rascunho' not in sys.argv:
    sys.exit('Faltam links da Espanha em CHECKOUTS/ETAPAS: ' + ', '.join(faltando) + '\n(use --rascunho para gerar mesmo assim)')

# o que já está em espanhol (as palavras da frase animada, refeitas antes) não volta a ser conferido
PRONTO = set(w for f in FRASE_ANIMADA for w in f.replace('|', ' ').split())

SEPARA = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)', re.S | re.I)
ESPACO = re.compile(r'\s+')

def euro(num):
    return num.replace('.', ',')

def precos(html):
    """dólar -> euro no formato espanhol (igual ao alemão), fora dos scripts"""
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
    """os parágrafos do data-word-reveal têm uma palavra por <span>: refaz cada um com as palavras em espanhol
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
    ("quero.textContent='Processing...'", "quero.textContent='Procesando...'"),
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

    troca('<html lang="en"', '<html lang="es-ES"')
    troca(CONFIG['site_us'], CONFIG['site_es'], obrigatorio=False)
    if CONFIG['pixel_us_landing'] in html:
        troca(CONFIG['pixel_us_landing'], CONFIG['pixel_es'])
    else:
        troca('"' + CONFIG['pixel_us_upsell'] + '"', '"' + CONFIG['pixel_es'] + '"', obrigatorio=False)
    troca("clarity('set', 'funil', 'en')", "clarity('set', 'funil', 'es')", obrigatorio=False)
    troca(r"currency(\s*:\s*)(['\"])USD\2", r"currency\1\2EUR\2", regex=True, obrigatorio=False)
    troca("og:locale\" content=\"en_US\"", "og:locale\" content=\"es_ES\"", obrigatorio=False)
    for de, para in SCRIPTS:
        troca(de, para, obrigatorio=False)
    html = re.sub(r'(?<![\d.])(\d{1,2}\.\d0)(?!\d)', lambda m: PRECOS.get(m.group(1), m.group(1)), html)
    for us, es_ in CHECKOUTS.items():
        if es_: troca(us, es_, obrigatorio=False)
    for us, es_ in ETAPAS.items():
        if es_: troca('/u/' + us, '/u/' + es_, obrigatorio=False)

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
    html = html.replace('<!-- GERADO por', '<!-- ES: gerado por _build/gerar_es.py a partir da página dos EUA. GERADO por', 1)

    # palavras mais compridas que no inglês: em celular estreito a tabela do upsell passava da borda
    if rel.startswith('complete-archive'):
        html = html.replace('</style>', '@media (max-width:380px){.tabela{font-size:12px}.tabela th,.tabela td{padding:10px 4px}.tabela th{font-size:10px;letter-spacing:0}}\n</style>', 1)
    destino = os.path.join(SAIDA, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    io.open(destino, 'w', encoding='utf8', newline='').write(html)

if faltas:
    lista = os.path.join(AQUI, 'textos_es_faltando.txt')
    io.open(lista, 'w', encoding='utf8').write('\n'.join('%s\t%s' % (k, ','.join(sorted(v))) for k, v in faltas.items()))
    erros.append('%d textos sem tradução (lista em %s)' % (len(faltas), lista))
if erros:
    print('ATENÇÃO:'); print('\n'.join(erros)); sys.exit(1)
print('ok: %d páginas em es/' % len(PAGINAS) + (' (RASCUNHO: faltam %d links)' % len(faltando) if faltando else ''))
