"""Gera /movies/ (VESPRO Movies™, EUA, KashPay) a partir do index.html em inglês.

    python _build/gerar_movies.py

Mesma lógica do _funis/gerar.js do Brasil (/filmes/): mesma página, muda só texto, cards, links e as artes
(assets/movies/, mesmos nomes de arquivo da página principal). A headline NUNCA muda.
Se algum trecho do index.html mudar e o gerador não achar, ele para e mostra qual foi.
"""
import io
from moeda_us import sem_us
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

CK = {  # KashPay
    "completa": "https://checkout.kashpay.com.br/checkout/checkout-1795933440553",        # VESPRO Movies + Signature · $19.90 (card)
    "completaUpsell": "https://checkout.kashpay.com.br/checkout/checkout-1795933478407",  # VESPRO Movies + Signature, special offer · $14.90 (pop-up)
    "essencial": "https://checkout.kashpay.com.br/checkout/checkout-1795933354629",       # VESPRO Movies · $9.90 (pop-up "no thanks")
}
CK_PRINCIPAL = {
    "completa": "https://checkout.kashpay.com.br/checkout/checkout-1795570288307",
    "completaUpsell": "https://checkout.kashpay.com.br/checkout/checkout-1795570323983",
    "essencial": "https://checkout.kashpay.com.br/checkout/checkout-1795570185385",
}
C = "VESPRO Movies™"
SIG = "VESPRO Signature Collection™"
Q = "80+"

html = sem_us(io.open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read())
erros = []


def troca(a, b, n=1):
    global html
    if a not in html:
        erros.append(a[:110])
        return
    html = html.replace(a, b) if n == 0 else html.replace(a, b, n)


troca("<!doctype html>\n", "<!doctype html>\n<!-- GERADO por _build/gerar_movies.py a partir do index.html. Não edite aqui. -->\n")

# caminhos: a página fica uma pasta abaixo da raiz, com as artes de filmes
html = re.sub(r'(^|[\s"\'(,])assets/', r"\1../assets/", html, flags=re.M)
html = html.replace('href="favicon.ico"', 'href="../favicon.ico"')
html = re.sub(r"\.\./assets/(desktop|celular)/", r"../assets/movies/\1/", html)

# cabeçalho
troca("<title>VESPRO | 75 Oil Painting Wallpapers</title>", "<title>VESPRO | Movie Wallpapers in Oil Painting</title>")
html = re.sub(r'<meta name="description" content="[^"]*" />',
              '<meta name="description" content="Wallpapers inspired by cinema, painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment." />', html, count=1)
troca('content="75 wallpapers painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment."',
      'content="80+ movie scenes painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment."')
troca('<link rel="canonical" href="https://us.vesprowallpapers.com/" />', '<link rel="canonical" href="https://us.vesprowallpapers.com/movies/" />')
troca('<meta property="og:url" content="https://us.vesprowallpapers.com/" />', '<meta property="og:url" content="https://us.vesprowallpapers.com/movies/" />')

# checkout + pixel + clarity
for k, v in CK_PRINCIPAL.items():
    troca(v, CK[k], n=0)
troca("content_name: 'VESPRO Essential Collection'", "content_name: 'VESPRO Movies Collection'")
troca("clarity('set', 'funil', 'en');", "clarity('set', 'funil', 'movies');")

# 1. topo (headline intocável)
troca("75 wallpapers painted in impasto oil, made to look truly beautiful on your laptop and phone.<br>Texture, brushstrokes and colors that make your screen feel brand new.",
      f"{Q} scenes from films and series that defined an era, painted in impasto oil for your laptop and phone.<br>Texture, brushstrokes and that cinematic light that makes your screen feel brand new.")

# 2. galeria
troca("75 paintings in the Essential and 150 in the Complete.", f"{Q} movie artworks in {C}, plus 150 wallpapers in the {SIG}.")

# 5. o que vem
troca(">75 artworks</h3>", f">{Q} movie artworks</h3>")
troca("Paintings in different styles and compositions, all with the impasto oil look.",
      "Scenes from films and series that defined an era, all repainted in impasto oil.")
html_antes = html
html = re.sub(r"Darker, lighter, classic, abstract and plenty that look[^<]*",
              "Mafia, casinos, the perfect heist, a hero in the city at night and plenty that look incredible on a big screen.", html, count=1)
if html == html_antes:
    erros.append("Darker, lighter, classic, abstract...")

# 7. oferta: card de entrada
troca("<!-- Plano 1: Essencial", f"<!-- Plano 1: {C}")
troca("<!-- Plano 2: Completa", f"<!-- Plano 2: {C} + Signature")
troca(">Essential Collection</h3>", f">{C}</h3>")
troca("For those who just want the art, simple as that.", "For those who just want the movie artworks.")
troca(">75 wallpapers</span>", f">{Q} movie artworks</span>")
troca(">GET THE ESSENTIAL</button>", ">GET VESPRO MOVIES</button>")

# 7. oferta: card principal
troca(">Complete Collection</h3>", f">{C}<br>+ {SIG}</h3>")
troca("For those who want the whole collection.", "For those who want the movie artworks and the whole VESPRO™ collection.")
troca(">150</div>", ">+150</div>")
troca(">150 wallpapers</p>", f">{Q} movie artworks + 150 wallpapers</p>")
troca("You get every Essential artwork plus all the other versions and formats we made.",
      f"You get {C} plus the 150 wallpapers of the {SIG}, with every version and format.")
troca(">150 wallpapers in 4K</span>", f">{C} + {SIG} (150 wallpapers) in 4K</span>")
troca("That is less than 14 cents per wallpaper.", "That is less than 9 cents per wallpaper.")
troca(">GET THE COMPLETE COLLECTION</a>", ">GET MOVIES + SIGNATURE</a>")

# pop-up
troca('But for just $5 more, you can take the <span class="font-serif italic font-normal">Complete</span>.',
      'But for just $5 more, you also get the <span class="font-serif italic font-normal">Signature Collection</span>.')
troca("On top of the 75 artworks, you get:", "On top of the movie artworks, you get:")
troca(">150 wallpapers in total</span>", f">150 wallpapers from the {SIG}</span>")
troca(">YES, I WANT THE COMPLETE</a>", ">YES, I WANT MOVIES + SIGNATURE</a>")
troca(">no thanks, I will stick with the Essential</a>", f">no thanks, just {C}</a>")

# nomes dos produtos nos botões (vão para o Pixel e o Clarity)
troca('data-name="Complete Collection (special offer)"', 'data-name="VESPRO Movies + Signature Collection (special offer)"', n=0)
troca('data-name="Complete Collection"', 'data-name="VESPRO Movies + Signature Collection"', n=0)
troca('data-name="Essential Collection"', 'data-name="VESPRO Movies Collection"', n=0)

# 8. dúvidas
troca("What is the difference between the Essential and the Complete Collection?",
      f"What is the difference between {C} alone and with the {SIG}?")
troca("The Essential has 75 wallpapers in 4K. The Complete has twice as many (150), with every painting also in a Gold version, plus ultrawide, iPad and lock screen formats, bonuses and an extended guarantee.",
      f"{C} has {Q} movie artworks in 4K. With the {SIG}, you get those artworks plus 150 wallpapers, with a Gold version, ultrawide, iPad and lock screen formats, bonuses and an extended guarantee.")

# barra fixa
troca(">75 wallpapers in 4K</p>", ">80+ movie wallpapers</p>")

if erros:
    print("NÃO ACHEI no index.html (nada foi gravado):")
    for e in erros:
        print("  -", e)
    sys.exit(1)

corpo = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", "", html[html.find("<body"):], flags=re.S)
sobras = [s for s in ["Essential", "75 wallpapers", "75 artworks", "75 paintings", "Complete Collection"] if s in corpo]
os.makedirs(os.path.join(RAIZ, "movies"), exist_ok=True)
from neve import com_neve  # neve de Natal (ver _build/neve.py)
html = com_neve(html, '../')
io.open(os.path.join(RAIZ, "movies", "index.html"), "w", encoding="utf-8", newline="\n").write(html)
print("movies: ok", len(html), "| ainda aparece:", sobras)
