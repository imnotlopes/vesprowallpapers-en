# -*- coding: utf-8 -*-
"""Rodapé (Privacy, Terms, Contact) e bloco "como você recebe" (vídeo da área de membros) das páginas dos EUA.

Rode por ÚLTIMO, depois de qualquer gerador:   python -X utf8 _build/rodape_entrega.py
Pode rodar quantas vezes quiser: nunca duplica.

- Cria /privacy/, /terms/ e /contact/ e liga os três links do rodapé das páginas dos EUA.
- Põe o bloco com o vídeo da área de membros em dois lugares, cada um com o vídeo do que a pessoa compra ali:
  página principal (Essential e Complete) e páginas collections/ (downsell com as 200 exclusivas).
- As páginas dos outros países nascem da página dos EUA: nelas o rodapé volta para "#" (lá essas páginas não existem)
  e o bloco entra com o texto na língua do país (TEXTOS). O vídeo é o mesmo, em inglês, por decisão do dono (02/01/2027).
- As páginas "-mp" (Mundpay) têm gerador próprio e ficam de fora.
Vídeos sem legenda e sem som enquanto não há voz. Com a voz pronta: trocar o arquivo em TIPOS e tirar o "muted" do bloco.
"""
import os, re
from collections import Counter
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAISES = ('ae', 'de', 'es', 'fr', 'it', 'uk')
EMAIL, MEMBROS, INSTA = 'support@vesprowallpapers.com', 'https://members.vesprowallpapers.com/', 'https://www.instagram.com/vesprowallpapers.co/'
DATA = 'December 31, 2026'
ml = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
area = f'<a href="{MEMBROS}">members.vesprowallpapers.com</a>'

PAGINAS = {
 'privacy': ('Privacy', 'your data, <span class="serif">in plain words</span>', f'Last updated: {DATA}', [
  ('What we collect', ['When you buy: your name, your email, your country, your phone number if the checkout asks for it, and what you bought.',
                       'When you visit: the pages you see, your clicks, your type of device, your approximate location and the ad that brought you here.']),
  ('What we do not see', ['Your full card number. The payment is handled by our payment provider, who tells us whether it was approved.']),
  ('What we use it for', ['To open your members area and deliver what you bought.', 'To answer your messages, process refunds and prevent fraud.',
                          'To understand what works on the site and in our ads.', 'To email you about your order and, sometimes, about our collections. You can ask us to stop at any time.']),
  ('Who helps us', ['Meta, Google Analytics, Microsoft Clarity and Trackify measure visits, clicks and ad results. Some of them use cookies, which you can block or delete in your browser.',
                    'Our payment, hosting and database providers keep the store and the members area running.', 'We do not sell customer lists.']),
  ('How long we keep it', ['Your purchase record stays with us while your access is active, and for as long as tax and accounting rules require.']),
  ('Your choices', [f'You can ask to see, correct or delete your data. Write to {ml} from the email you used to buy.', 'Your members area depends on your purchase record. If we delete it, the access ends too.']),
 ]),
 'terms': ('Terms', 'the rules, <span class="serif">short and clear</span>', f'Last updated: {DATA}', [
  ('What you are buying', ['Digital wallpapers: image files for your phone, laptop and other screens. Nothing is shipped to your home.']),
  ('Price and payment', ['One-time payment, in US dollars. No subscription and no monthly fee.', 'You see the full price before you pay.']),
  ('How you receive it', [f'Your access opens as soon as the payment is approved. Go to {area} and sign in with the email you used to buy. There is no password.',
                          'You can come back and download your wallpapers again.']),
  ('Guarantee and refunds', ['30 days for the VESPRO Complete Collection and for VESPRO Movies with the Signature Collection.', '7 days for the VESPRO Essential Collection, for VESPRO Movies and for any extra collection.',
                             f'The period starts on the day of the purchase. Write to {ml} within it and we give you 100% of your money back.']),
  ('How you can use the art', ['Use it on your own screens, as many as you like.', 'Please do not resell the files, share the download links or publish the artworks as your own.']),
  ('Questions', [f'Write to {ml}. A real person answers.']),
 ]),
 'contact': ('Contact', 'talk to <span class="serif">a real person</span>', 'We answer within one working day, Monday to Friday.', [
  ('Email', [ml]),
  ('Instagram', [f'<a href="{INSTA}" target="_blank" rel="noopener">@vesprowallpapers.co</a>']),
  ('Already bought?', [f'Your wallpapers are at {area}. Sign in with the email you used to buy.']),
  ('Want a refund?', ['Send us an email from the address you used to buy. You do not need to explain why.']),
 ]),
}

CSS = '''@font-face{font-family:Inter;src:url(/assets/fonts/inter-latin.woff2) format("woff2");font-weight:100 900;font-display:swap}
@font-face{font-family:"Instrument Serif";src:url(/assets/fonts/instrument-serif-italic-latin.woff2) format("woff2");font-style:italic;font-display:swap}
*{box-sizing:border-box}
html,body{margin:0;background:#060a10;color:#fff;font-family:Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
body{min-height:100vh;display:flex;flex-direction:column;background-image:linear-gradient(rgba(4,7,12,.86),rgba(4,7,12,.86)),url(/assets/tex/impasto-navy.webp);background-size:auto,760px}
.w{width:100%;max-width:680px;margin:0 auto;padding:0 22px}
header{padding:28px 0 0}header img{display:block;width:132px;height:auto}
h1{font-size:clamp(38px,9vw,58px);line-height:1.05;letter-spacing:-1.5px;font-weight:500;margin:44px 0 12px;text-wrap:balance}
h1:first-letter{text-transform:uppercase}
.serif{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400}
.d{color:#a9b0ba;font-size:15px;margin:0 0 36px}
section{border-top:1px solid rgba(255,255,255,.12);padding:24px 0 22px}
h2{font-size:19px;font-weight:600;letter-spacing:-.2px;margin:0 0 10px}
p{font-size:16.5px;line-height:1.6;color:#dfe3e8;margin:0 0 10px;overflow-wrap:anywhere}p:last-child{margin:0}
a{color:#e6c98c;text-underline-offset:3px}a:focus-visible{outline:2px solid #d9b878;outline-offset:3px;border-radius:3px}
main{flex:1}
footer{border-top:1px solid rgba(255,255,255,.12);margin-top:26px;padding:26px 0 34px;font-size:14px;color:#a9b0ba}
footer .w{display:flex;flex-wrap:wrap;gap:10px 22px}footer a{color:#dfe3e8;text-decoration:none;padding:6px 0}footer a:hover{text-decoration:underline}footer span{padding:6px 0;margin-right:auto}@media(max-width:560px){footer span{flex-basis:100%}}'''

def pagina(slug):
    nome, h1, d, secs = PAGINAS[slug]
    corpo = '\n'.join(f'<section><h2>{t}</h2>' + ''.join(f'<p>{x}</p>' for x in ps) + '</section>' for t, ps in secs)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{nome} | VESPRO™</title>
<meta name="description" content="{nome} page of the VESPRO™ wallpaper store.">
<meta name="theme-color" content="#060a10">
<link rel="icon" href="/favicon.ico?v=lg2" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/logo/favicon-32.png?v=lg2">
<!-- GERADA por _build/rodape_entrega.py: mude o texto lá -->
<style>
{CSS}
</style>
</head>
<body>
<header><div class="w"><a href="/" aria-label="VESPRO, home page"><img src="/assets/logo/vespro-nova.webp" alt="VESPRO" width="480" height="157"></a></div></header>
<main class="w">
<h1>{h1}</h1>
<p class="d">{d}</p>
{corpo}
</main>
<footer><div class="w"><span>© 2026 VESPRO. All rights reserved.</span><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/contact/">Contact</a></div></footer>
</body>
</html>
'''

FIM = '<!-- /Como recebe -->'
BLOCO_RE = r'<!-- Como recebe [^>]*-->.*?' + re.escape(FIM) + r'\s*'
TIPOS = {
 'exclusivas': dict(ini='<!-- Como recebe as 200 exclusivas -->', classe='recebe', h2='', css='', video='members-exclusives.mp4?v=1', poster='members-exclusives-poster.webp?v=3',
  titulo='How you receive <span class="serif">the 200 exclusives</span>',
  sub='They open in your members area right after the payment. Here is the whole path, from signing in to your new wallpaper.',
  rotulo='Video of the members area: signing in, opening the exclusive paintings, downloading one and setting it as the wallpaper',
  passos=[(0, 'Sign in with your email', 'Go to members.vesprowallpapers.com and use the email from your purchase. No password.'),
          (8.1, 'Open the Exclusive Expansion', 'The 200+ exclusives open right there, inside your members area.'),
          (11.6, 'Choose your screen', '99 wallpapers for phone, 153 for laptop and desktop, 50 for iPad and 50 for ultrawide. The Golden Collection is in there too.'),
          (19.3, 'Pick it and download it', 'See the painting large, tap Download and make it your wallpaper.')]),
 'principal': dict(ini='<!-- Como recebe a coleção -->', classe='recebe px-6 py-20 md:py-36 border-t border-border/30', h2=' class="text-4xl md:text-6xl font-medium tracking-[-1px] text-center mb-4"',
  css='.recebe{margin:0}.recebe .rs{font-size:17px;margin-bottom:34px}@media (min-width:960px){.recebe .rs{margin-bottom:56px}}', video='members-area.mp4?v=1', poster='members-area-poster.webp?v=2',
  titulo='Inside your <span class="font-serif italic font-normal">members area</span>',
  sub='It opens right after the payment. The video shows the Complete Collection.',
  rotulo='Video of the members area: signing in, opening the collection, downloading a painting and setting it as the wallpaper',
  passos=[(0, 'Sign in with your email', 'Go to members.vesprowallpapers.com and use the email from your purchase. No password.'),
          (8.1, 'Open your collection', 'The paintings open right there, inside your members area.'),
          (11.6, 'Choose your screen', 'Phone and laptop in both collections. iPad and ultrawide come with the Complete.'),
          (19.3, 'Pick it and download it', 'See the painting large, tap Download and make it your wallpaper.')]),
}
BLOCO = '''{INI}
<section class="{CLASSE}" id="como-recebe">
<style>
.recebe{margin:52px 0 8px}
.recebe h2{margin-top:0;text-wrap:balance}
.recebe .rs{text-align:center;color:#cfd4da;font-size:16px;line-height:1.55;max-width:460px;margin:0 auto 26px;text-wrap:balance}
.recebe .rg{display:grid;gap:28px;justify-items:center}
.recebe .tel{width:min(280px,76vw);padding:8px;border-radius:44px;background:#05080d;border:1px solid rgba(217,184,120,.45);box-shadow:0 34px 80px -36px #000}
.recebe video{display:block;width:100%;height:auto;aspect-ratio:320/693;border-radius:36px;background:#060a10}
.recebe ol{list-style:none;margin:0;padding:0;width:100%;max-width:440px;display:grid;gap:6px}
.recebe li button{display:grid;grid-template-columns:34px 1fr;gap:14px;width:100%;text-align:left;padding:14px;border-radius:14px;border:1px solid transparent;background:none;color:#fff;font:inherit;cursor:pointer;transition:background-color .25s,border-color .25s}
.recebe li button[aria-current]{background:rgba(217,184,120,.09);border-color:rgba(217,184,120,.42)}
.recebe li button:focus-visible{outline:2px solid var(--gold,#d9b878);outline-offset:2px}
.recebe li i{font-style:normal;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-size:14px;font-weight:700;border:1px solid rgba(217,184,120,.6);color:var(--gold,#d9b878)}
.recebe li button[aria-current] i{background:var(--gold,#d9b878);color:#060a10}
.recebe li b{display:block;font-size:17px;font-weight:600;line-height:1.35}
.recebe li small{display:block;font-size:14.5px;line-height:1.5;color:#b9c0c9;margin-top:3px}
.recebe .rn{text-align:center;color:#b9c0c9;font-size:14.5px;margin:22px auto 0;max-width:460px;text-wrap:balance}
@media (min-width:960px){.recebe{margin-top:80px}.recebe .rg{grid-template-columns:auto 1fr;gap:72px;align-items:center;max-width:820px;margin:0 auto}.recebe .tel{width:300px}}{CSS}
</style>
<h2{H2}>{TITULO}</h2>
<p class="rs">{SUB}</p>
<div class="rg">
<div class="tel"><video muted loop playsinline preload="none" poster="{A}assets/video/{POSTER}" data-src="{A}assets/video/{VIDEO}" width="640" height="1386" aria-label="{ROTULO}"></video></div>
<ol>
{LI}
</ol>
</div>
<p class="rn">{FICA}</p>
<script>
(function(){
  var s=document.getElementById('como-recebe'),v=s.querySelector('video'),bs=[].slice.call(s.querySelectorAll('[data-t]'));
  var calmo=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function carrega(){ if(!v.getAttribute('src')) v.src=v.getAttribute('data-src'); }
  function toca(){ carrega(); var p=v.play(); if(p&&p.catch) p.catch(function(e){ if(e&&e.name==='NotAllowedError') v.controls=true; }); }
  // no celular os passos ficam abaixo do vídeo: tocar num passo traz o vídeo de volta para a tela
  function mostra(){ var r=v.getBoundingClientRect(),h=innerHeight; if(r.top<0||r.bottom>h) v.scrollIntoView({block:'center',behavior:calmo?'auto':'smooth'}); }
  // passo tocado antes de o vídeo carregar: guarda o ponto e pula assim que der, sem recomeçar o carregamento
  var alvo=null;
  function marca(){ var n=alvo===null?v.currentTime:alvo,a=0; bs.forEach(function(b,i){ if(n>=+b.getAttribute('data-t')-.1) a=i; }); bs.forEach(function(b,i){ if(i===a) b.setAttribute('aria-current','step'); else b.removeAttribute('aria-current'); }); }
  v.addEventListener('timeupdate',marca); v.addEventListener('seeked',marca);
  v.addEventListener('loadedmetadata',function(){ if(alvo!==null){ v.currentTime=alvo; alvo=null; } });
  bs.forEach(function(b){ b.addEventListener('click',function(){ var t=+b.getAttribute('data-t'); mostra();
    if(v.readyState>0) v.currentTime=t; else alvo=t;
    marca(); toca(); }); });
  if(calmo||!('IntersectionObserver' in window)){ v.controls=true; carrega(); return; }
  // só baixa o vídeo quando ele aparece, e pausa fora da tela
  new IntersectionObserver(function(e){ if(e[e.length-1].intersectionRatio>=.25) toca(); else v.pause(); },{threshold:[0,.25,.5]}).observe(v);
})();
</script>
</section>
''' + FIM + '\n\n  '

FICA = 'Your collection stays in your members area, so you can come back and download it again.'
SANS = 'class="font-serif italic font-normal"'
# texto de cada língua: título, frase, descrição do vídeo e os 4 passos (os tempos são os do vídeo)
TEXTOS = {
 'de': dict(fica='Deine Kollektion bleibt in deinem Mitgliederbereich. Du kannst also zurückkommen und sie noch einmal herunterladen.',
  principal=(f'Ein Blick in deinen <span {SANS}>Mitgliederbereich</span>', 'Er öffnet sich direkt nach der Zahlung. Das Video zeigt die Complete Collection.',
   'Video vom Mitgliederbereich: anmelden, die Kollektion öffnen, ein Gemälde herunterladen und als Hintergrund einstellen',
   [('Melde dich mit deiner E-Mail an', 'Geh auf members.vesprowallpapers.com und nutze die E-Mail aus deinem Kauf. Ohne Passwort.'),
    ('Öffne deine Kollektion', 'Die Gemälde öffnen sich direkt dort, in deinem Mitgliederbereich.'),
    ('Wähle deinen Bildschirm', 'Handy und Laptop in beiden Kollektionen. iPad und Ultrawide kommen mit der Complete.'),
    ('Aussuchen und herunterladen', 'Sieh dir das Gemälde groß an, tippe auf Herunterladen und mach es zu deinem Wallpaper.')]),
  exclusivas=('So bekommst du <span class="serif">die 200 Exklusiven</span>', 'Sie öffnen sich direkt nach der Zahlung in deinem Mitgliederbereich. Hier siehst du den ganzen Weg, von der Anmeldung bis zu deinem neuen Wallpaper.',
   'Video vom Mitgliederbereich: anmelden, die exklusiven Gemälde öffnen, eins herunterladen und als Hintergrund einstellen',
   [None, ('Öffne die Exclusive Expansion', 'Die 200+ Exklusiven öffnen sich direkt dort, in deinem Mitgliederbereich.'),
    ('Wähle deinen Bildschirm', '99 Wallpaper fürs Handy, 153 für Laptop und Desktop, 50 fürs iPad und 50 für Ultrawide. Die Golden Collection ist auch dabei.'), None])),
 'fr': dict(fica='Votre collection reste dans votre espace membres, vous pouvez donc revenir et la télécharger à nouveau.',
  principal=(f'L’intérieur de votre <span {SANS}>espace membres</span>', 'Il s’ouvre juste après le paiement. La vidéo montre la Complete Collection.',
   'Vidéo de l’espace membres : se connecter, ouvrir la collection, télécharger une peinture et la mettre en fond d’écran',
   [('Connectez-vous avec votre e-mail', 'Allez sur members.vesprowallpapers.com et utilisez l’e-mail de votre achat. Sans mot de passe.'),
    ('Ouvrez votre collection', 'Les peintures s’ouvrent directement là, dans votre espace membres.'),
    ('Choisissez votre écran', 'Smartphone et ordinateur portable dans les deux collections. iPad et ultrawide avec la Complete.'),
    ('Choisissez et téléchargez', 'Voyez la peinture en grand, touchez Télécharger et faites-en votre fond d’écran.')]),
  exclusivas=('Comment vous recevez <span class="serif">les 200 exclusivités</span>', 'Elles s’ouvrent dans votre espace membres juste après le paiement. Voici tout le chemin, de la connexion à votre nouveau fond d’écran.',
   'Vidéo de l’espace membres : se connecter, ouvrir les peintures exclusives, en télécharger une et la mettre en fond d’écran',
   [None, ('Ouvrez l’Exclusive Expansion', 'Les plus de 200 exclusivités s’ouvrent directement là, dans votre espace membres.'),
    ('Choisissez votre écran', '99 fonds d’écran pour smartphone, 153 pour ordinateur, 50 pour iPad et 50 pour ultrawide. La Golden Collection est dedans aussi.'), None])),
 'it': dict(fica='La tua collezione resta nella tua area membri, così puoi tornare e scaricarla di nuovo.',
  principal=(f'Dentro la tua <span {SANS}>area membri</span>', 'Si apre subito dopo il pagamento. Il video mostra la Complete Collection.',
   'Video dell’area membri: accedere, aprire la collezione, scaricare un dipinto e impostarlo come sfondo',
   [('Entra con la tua email', 'Vai su members.vesprowallpapers.com e usa l’email dell’acquisto. Senza password.'),
    ('Apri la tua collezione', 'I dipinti si aprono proprio lì, dentro la tua area membri.'),
    ('Scegli il tuo schermo', 'Smartphone e portatile in entrambe le collezioni. iPad e ultrawide sono nella Complete.'),
    ('Scegli e scarica', 'Guarda il dipinto in grande, tocca Scarica e fanne il tuo sfondo.')]),
  exclusivas=('Come ricevi <span class="serif">le 200 esclusive</span>', 'Si aprono nella tua area membri subito dopo il pagamento. Ecco tutto il percorso, dall’accesso al tuo nuovo sfondo.',
   'Video dell’area membri: accedere, aprire i dipinti esclusivi, scaricarne uno e impostarlo come sfondo',
   [None, ('Apri la Exclusive Expansion', 'Le oltre 200 esclusive si aprono proprio lì, dentro la tua area membri.'),
    ('Scegli il tuo schermo', '99 sfondi per smartphone, 153 per computer, 50 per iPad e 50 per ultrawide. C’è anche la Golden Collection.'), None])),
 'es': dict(fica='Tu colección se queda en tu área de miembros, así que puedes volver y descargarla otra vez.',
  principal=(f'Tu <span {SANS}>área de miembros</span> por dentro', 'Se abre justo después del pago. El vídeo muestra la Complete Collection.',
   'Vídeo del área de miembros: entrar, abrir la colección, descargar una pintura y ponerla de fondo de pantalla',
   [('Entra con tu correo', 'Ve a members.vesprowallpapers.com y usa el correo de tu compra. Sin contraseña.'),
    ('Abre tu colección', 'Las pinturas se abren ahí mismo, dentro de tu área de miembros.'),
    ('Elige tu pantalla', 'Móvil y portátil en las dos colecciones. iPad y ultrawide vienen con la Complete.'),
    ('Elige una y descárgala', 'Mira la pintura en grande, toca Descargar y ponla de fondo de pantalla.')]),
  exclusivas=('Cómo recibes <span class="serif">las 200 exclusivas</span>', 'Se abren en tu área de miembros justo después del pago. Aquí tienes todo el camino, desde que entras hasta tu nuevo fondo de pantalla.',
   'Vídeo del área de miembros: entrar, abrir las pinturas exclusivas, descargar una y ponerla de fondo de pantalla',
   [None, ('Abre la Exclusive Expansion', 'Las más de 200 exclusivas se abren ahí mismo, dentro de tu área de miembros.'),
    ('Elige tu pantalla', '99 fondos de pantalla para móvil, 153 para ordenador, 50 para iPad y 50 para ultrawide. La Golden Collection también está dentro.'), None])),
}

# "e-mail" não quebra no hífen (em francês o título do passo 1 ficava "e-" numa linha e "mail" na outra)
def junto(t): return re.sub(r'\be-mail\b', lambda m: '<span style="white-space:nowrap">' + m.group(0) + '</span>', t, flags=re.I)

def bloco(sobe, tipo, lingua='en'):
    T = dict(TIPOS[tipo]); fica = FICA
    if lingua in TEXTOS:
        L = TEXTOS[lingua]; fica = L['fica']; T['titulo'], T['sub'], T['rotulo'], ps = L[tipo]
        T['passos'] = [(t, *(p or L['principal'][3][i])) for i, ((t, _, _), p) in enumerate(zip(TIPOS[tipo]['passos'], ps))]
    li = '\n'.join(f'<li><button type="button" data-t="{t}"' + (' aria-current="step"' if i == 0 else '') + f'><i>{i+1}</i><span><b>{junto(a)}</b><small>{junto(b)}</small></span></button></li>' for i, (t, a, b) in enumerate(T['passos']))
    h = BLOCO
    for k, v in dict(INI=T['ini'], CLASSE=T['classe'], CSS=T['css'], H2=T['h2'], TITULO=T['titulo'], SUB=T['sub'], POSTER=T['poster'], VIDEO=T['video'], ROTULO=T['rotulo'], FICA=fica, A=sobe, LI=li).items(): h = h.replace('{' + k + '}', v)
    return h

NOMES = {'Privacy': '/privacy/', 'Terms': '/terms/', 'Contact': '/contact/'}
RODAPE_VELHO = '<footer>VESPRO™ · all rights reserved</footer>'
RODAPE_NOVO = '<footer>VESPRO™ · all rights reserved<br><span style="display:inline-flex;gap:20px;margin-top:6px;font-size:13px">' + ''.join(f'<a href="{u}" style="color:#a9b0ba;padding:8px 0">{n}</a>' for n, u in NOMES.items()) + '</span></footer>'
CAMPO = '<section class="oferta card" id="oferta">'
CAMPO_PRINCIPAL = '<!-- 6. COMUNIDADE -->'  # o bloco entra antes dela, logo depois de "What is in the collection"

def le(p): return open(p, encoding='utf-8', newline='').read()
def grava(p, h, antes):
    if h != antes: open(p, 'w', encoding='utf-8', newline='').write(h); return 1
    return 0

if __name__ == '__main__':
    for slug in PAGINAS:
        os.makedirs(os.path.join(RAIZ, slug), exist_ok=True)
        open(os.path.join(RAIZ, slug, 'index.html'), 'w', encoding='utf-8', newline='\n').write(pagina(slug))
    us = blocos = paises = 0
    for pasta, dirs, arqs in os.walk(RAIZ):
        rel = os.path.relpath(pasta, RAIZ).replace(os.sep, '/'); topo = rel.split('/')[0]
        if rel == '.': dirs[:] = [d for d in dirs if d in PAISES + ('movies', 'collections', 'complete-archive')]
        if 'index.html' not in arqs: continue
        p = os.path.join(pasta, 'index.html'); a = h = le(p)
        if rel.endswith('-mp'): continue
        h = re.sub(BLOCO_RE, '', h, flags=re.S)
        if topo in PAISES:
            for u in NOMES.values(): h = h.replace(f'href="{u}"', 'href="#"')
            h = re.sub(r'(<footer>VESPRO™ · [^<]*)<br><span style="display:inline-flex.*?</span></footer>', r'\1</footer>', h, flags=re.S)
            # quantos "../" a página usa para achar assets/ (a página B da Itália usa "/assets/")
            sobe = Counter(re.findall(r'(?:src|href)="((?:\.\./)*|/)assets/', h)).most_common(1)[0][0]
            if CAMPO_PRINCIPAL in h and '/movies' not in rel: h = h.replace(CAMPO_PRINCIPAL, bloco(sobe, 'principal', topo).rstrip() + '\n' + CAMPO_PRINCIPAL, 1); blocos += 1
            elif '/collections' in rel:
                if h.count(CAMPO) != 1: raise SystemExit(f'{rel}: não achei o lugar do bloco')
                h = h.replace(CAMPO, bloco(sobe, 'exclusivas', topo) + CAMPO); blocos += 1
            paises += grava(p, h, a); continue
        for n, u in NOMES.items(): h = re.sub(r'<a href="#"([^>]*)>' + n + '</a>', rf'<a href="{u}"\1>{n}</a>', h)
        h = h.replace(RODAPE_VELHO, RODAPE_NOVO)
        if topo == 'collections':
            if h.count(CAMPO) != 1: raise SystemExit(f'{rel}: não achei o lugar do bloco')
            h = h.replace(CAMPO, bloco('../' * (rel.count('/') + 1), 'exclusivas') + CAMPO); blocos += 1
        if rel == '.':
            if h.count(CAMPO_PRINCIPAL) != 1: raise SystemExit('página principal: não achei o lugar do bloco')
            h = h.replace(CAMPO_PRINCIPAL, bloco('', 'principal').rstrip() + '\n' + CAMPO_PRINCIPAL); blocos += 1
        if not all(f'href="{u}"' in h for u in NOMES.values()): raise SystemExit(f'{rel}: rodapé sem os três links')
        us += grava(p, h, a)
    print(f'páginas dos EUA mudadas: {us} | com o bloco do vídeo: {blocos} | páginas de países mudadas: {paises}')
