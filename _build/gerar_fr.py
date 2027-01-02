# Gera as páginas da FRANÇA (fr.vesprowallpapers.com, euro, francês da França) a partir das páginas dos EUA.
# Uso, dentro de "SITES\landing Impasto inglês":   python _build/gerar_fr.py   (--rascunho enquanto faltar link da KashPay)
# Rode DEPOIS de gerar.py, gerar_movies.py e gerar_upsells.py (ele lê index.html, movies/, complete-archive/ e collections/).
#
# Copiado do gerar_es.py (21/12/2026). Grava tudo em fr/. Na Vercel, o projeto vesprowallpapers-fr (ainda não criado) junta
# fr/ + assets/ + favicon.ico na pasta _fr_public (passos em _build/vercel_fr.sh).
# Preços: os mesmos da Alemanha (7,90 € / 15,90 € / pop-up 11,90 €), ver PRECOS. Checkout no endereço .com da KashPay. Formato francês (7,90 €).
# Tradução: _build/textos_fr.py (inglês da página dos EUA -> francês da França, "vous", ordinateur, smartphone, fond d'écran).
# Se a página dos EUA ganhar um texto novo, o gerador para e lista o que falta traduzir. Não editar fr/ à mão.
import io, os, re, sys
from moeda_us import sem_us
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SAIDA = os.path.join(RAIZ, 'fr')
sys.path.insert(0, AQUI)
from textos_fr import TEXTOS, ATRIBUTOS, FRASE_ANIMADA, MANTER

# tipografia francesa: espaço inseparável antes de ? ! : ; » e depois de « (não deixa a pontuação cair sozinha na linha de baixo)
def espaco_fino(t):
    t = re.sub(r' ([?!:;»%])', '\u00a0\\1', t)
    return t.replace('« ', '«\u00a0')
TEXTOS = {k: espaco_fino(v) for k, v in TEXTOS.items()}
ATRIBUTOS = {k: espaco_fino(v) for k, v in ATRIBUTOS.items()}

CONFIG = {
    'site_us': 'https://us.vesprowallpapers.com',
    'site_fr': 'https://fr.vesprowallpapers.com',
    # pixel das campanhas e dos checkouts da KashPay (VESPRO Brasil). O pixel US não entra no fr.
    'pixel_us_landing': '1781303226340709,1665089428567245',
    'pixel_us_upsell': '1665089428567245',
    'pixel_fr': '1781303226340709',
}

# checkouts da KashPay: EUA (dólar) -> França (euro). Preencher ao criar os produtos " · FR" (ids em _build/fr-kashpay/ids.md).
CHECKOUTS = {
    'checkout-1795570185385': 'checkout-1797830945131',  # Essential Collection
    'checkout-1795570288307': 'checkout-1797831123589',  # Complete Collection
    'checkout-1795570323983': 'checkout-1797831141434',  # Complete Collection (Special Offer)
    'checkout-1795933354629': 'checkout-1797831274119',  # Movies Collection
    'checkout-1795933440553': 'checkout-1797831294009',  # Movies + Signature Collection
    'checkout-1795933478407': 'checkout-1797831320972',  # Movies + Signature Collection (Special Offer)
}

# links das etapas dos funis de upsell/downsell: EUA -> França (preencher com os /u/ dos funis FR)
ETAPAS = {
    # upsell Complete Archive
    'd3ef68dd5f9ebc79': 'fa668926f7877942',  # Essential -> /complete-archive/essential/ 27,90 €
    '8a46e134384515b7': '5560888eeb27ddb7',  # Special Offer -> /complete-archive/complete-offer/ 23,90 €
    '782a0c105804ba13': 'd1159bd1b2197529',  # Complete -> /complete-archive/complete/ 19,90 €
    '038e14956d005393': 'ea4a1916424632c1',  # Movies -> /complete-archive/movies/ 27,90 €
    '590dd2d533ffd51f': '644ee198d09a20fb',  # Movies + Signature -> /complete-archive/movies-signature/ 19,90 €
    '1a1a61b6bbf4faf1': 'cefd70e0ba3414ce',  # Movies + Signature (Special Offer) -> /complete-archive/movies-signature-offer/ 23,90 €
    # downsell Collections + 200 Exclusives
    'fea9359a86910134': 'e7dfa5d889a063ab',  # Essential -> /collections/essential/ 15,90 €
    '22b7993b95e9b0db': '30be98a882a15498',  # Special Offer -> /collections/complete-offer/ 12,90 €
    '42db9a4ff57a6322': '36482b13146d5dd0',  # Complete -> /collections/complete/ 11,90 €
    '63c3c9438945c877': '82ce1069887a67d7',  # Movies -> /collections/movies/ 15,90 €
    'c5f05ab18b2fc9e6': '7683fe2e5f2fd53f',  # Movies + Signature -> /collections/movies-signature/ 11,90 €
    '4d5127668f456d84': 'e6f81c53d67fe973',  # Movies + Signature (Special Offer) -> /collections/movies-signature-offer/ 12,90 €
}

# preço dos EUA -> preço da França. 21/12/2026, escolha final do dono: "pode usar o mesmo preço da alemanha"
# (7,90 / 15,90 €, pop-up 11,90 €, como _build/de-kashpay/ids.md desde 11/12/2026). Roda no HTML dos EUA, antes da troca para euro.
PRECOS = {
    '9.90': '7.90',    # Essential, Movies, "cada coleção nova custa"
    '19.90': '15.90',  # Complete, Movies + Signature, downsell Essential/Movies
    '14.90': '11.90',  # pop-up, Movies + Signature (Special Offer), downsell Complete/Movies + Signature
    '4.90': '3.90',    # bumps
    '12.90': '9.90',   # combo 3 em 1
    '7.90': '5.90',    # bundle Shadows + Sporting
    '34.90': '27.90', '29.90': '23.90', '25.90': '19.90',  # upsell Archive
    '16.90': '12.90',  # downsell dos pop-ups
    '44.80': '35.80', '45.80': '35.80',  # total pago + upsell (soma_total confere versão por versão)
    '49.60': '39.60',  # "bought separately" do downsell (15.90 + 3 x 7.90)
}
# textos em francês que dependem do preço (diferença do pop-up e preço por wallpaper). Rodam depois da tradução, nesta ordem.
TEXTOS_PRECO = [
    ('5 € de plus', '4 € de plus'),                                                     # pop-up 11,90 - Essential 7,90
    ('moins de 14 centimes par fond d’écran', 'moins de 11 centimes par fond d’écran'),  # 15,90 / 150
    ('moins de 9 centimes par fond d’écran', 'moins de 7 centimes par fond d’écran'),    # 15,90 / 230
    ('Moins de 18 centimes par fond d’écran', 'Moins de 15 centimes par fond d’écran'),  # upsell 27,90
]

def soma_total(html):
    """no window.VERSOES do upsell, total = pagou + preco, refeito versão por versão (com outra tabela de preços,
    o Essential e o Special Offer podem deixar de dar o mesmo total, como nos EUA)."""
    def fn(m):
        total = '%.2f' % (float(m.group(2)) + float(m.group(4)))
        return m.group(1) + m.group(2) + m.group(3) + m.group(4) + m.group(5) + total + m.group(6)
    return re.sub(r'("pagou": ")([\d.]+)(",\s*"preco": ")([\d.]+)(",\s*"total": ")[\d.]+(")', fn, html)

PAGINAS = ['index.html', 'movies/index.html', 'complete-archive/index.html', 'collections/index.html']
for pasta in ('complete-archive', 'collections'):
    for v in ('essential', 'complete-offer', 'complete', 'movies', 'movies-signature', 'movies-signature-offer'):
        PAGINAS.append('%s/%s/index.html' % (pasta, v))

faltando = [k for k, v in list(CHECKOUTS.items()) + list(ETAPAS.items()) if not v]
if faltando and '--rascunho' not in sys.argv:
    sys.exit('Faltam links da França em CHECKOUTS/ETAPAS: ' + ', '.join(faltando) + '\n(use --rascunho para gerar mesmo assim)')

# o que já está em francês (as palavras da frase animada, refeitas antes) não volta a ser conferido
PRONTO = set(w for f in FRASE_ANIMADA for w in f.replace('|', ' ').split())

SEPARA = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)', re.S | re.I)
ESPACO = re.compile(r'\s+')

def euro(num):
    return num.replace('.', ',')

def precos(html):
    """dólar -> euro no formato francês (7,90 €), fora dos scripts"""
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
    """os parágrafos do data-word-reveal têm uma palavra por <span>: refaz cada um com as palavras em francês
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
    ("quero.textContent='Processing...'", "quero.textContent='Traitement...'"),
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

    troca('<html lang="en"', '<html lang="fr-FR"')
    troca(CONFIG['site_us'], CONFIG['site_fr'], obrigatorio=False)
    if CONFIG['pixel_us_landing'] in html:
        troca(CONFIG['pixel_us_landing'], CONFIG['pixel_fr'])
    else:
        troca('"' + CONFIG['pixel_us_upsell'] + '"', '"' + CONFIG['pixel_fr'] + '"', obrigatorio=False)
    troca("clarity('set', 'funil', 'en')", "clarity('set', 'funil', 'fr')", obrigatorio=False)
    troca(r"currency(\s*:\s*)(['\"])USD\2", r"currency\1\2EUR\2", regex=True, obrigatorio=False)
    troca("og:locale\" content=\"en_US\"", "og:locale\" content=\"fr_FR\"", obrigatorio=False)
    for de, para in SCRIPTS:
        troca(de, para, obrigatorio=False)
    html = re.sub(r'(?<![\d.])(\d{1,2}\.\d0)(?!\d)', lambda m: PRECOS.get(m.group(1), m.group(1)), html)
    html = soma_total(html)
    for us, fr_ in CHECKOUTS.items():
        if fr_: troca(us, fr_, obrigatorio=False)
    for us, fr_ in ETAPAS.items():
        if fr_: troca('/u/' + us, '/u/' + fr_, obrigatorio=False)

    # 21/12/2026, pedido do dono: checkout no endereço .com da KashPay (voltou a funcionar), não .com.br
    troca('kashpay.com.br', 'kashpay.com', obrigatorio=False)
    html = precos(html)
    if 'data-word-reveal' in html:
        html, ok = frase_animada(html)
        if not ok: erros.append('%s: não achei a frase animada' % rel)
    html = traduz_texto(rel, html, faltas)
    html = traduz_atributos(rel, html, faltas)
    for de, para in TEXTOS_PRECO:
        troca(de, para, obrigatorio=False)

    for resto in ['us.vesprowallpapers', "'USD'", '"USD"', 'kashpay.com.br']:
        if resto in html: erros.append('%s: sobrou %s' % (rel, resto))
    for k, v in list(CHECKOUTS.items()) + [('/u/' + a, b) for a, b in ETAPAS.items()]:
        if v and k in html: erros.append('%s: sobrou %s' % (rel, k))
    visivel = re.sub(r'<script\b.*?</script>|<style\b.*?</style>', '', html, flags=re.S)
    if '$' in re.sub(r'<[^>]+>', '', visivel):
        erros.append('%s: sobrou símbolo de dólar' % rel)
    html = html.replace('<!-- GERADO por', '<!-- FR: gerado por _build/gerar_fr.py a partir da página dos EUA. GERADO por', 1)

    # palavras mais compridas que no inglês: em celular estreito a tabela do upsell passava da borda
    if rel.startswith('complete-archive'):
        html = html.replace('</style>', '@media (max-width:380px){.tabela{font-size:12px}.tabela th,.tabela td{padding:10px 4px}.tabela th{font-size:10px;letter-spacing:0}}\n</style>', 1)
    destino = os.path.join(SAIDA, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    io.open(destino, 'w', encoding='utf8', newline='').write(html)

if faltas:
    lista = os.path.join(AQUI, 'textos_fr_faltando.txt')
    io.open(lista, 'w', encoding='utf8').write('\n'.join('%s\t%s' % (k, ','.join(sorted(v))) for k, v in faltas.items()))
    erros.append('%d textos sem tradução (lista em %s)' % (len(faltas), lista))
if erros:
    print('ATENÇÃO:'); print('\n'.join(erros)); sys.exit(1)
print('ok: %d páginas em fr/' % len(PAGINAS) + (' (RASCUNHO: faltam %d links)' % len(faltando) if faltando else ''))
