# Gera a landing em inglês (mundo, preços em dólar, checkout Stripe) a partir da landing BR atual.
# Uso, dentro de "SITES\landing Impasto inglês":   python _build/gerar.py
# (baseado no gerador da landing za; lá é rand e Lojou, aqui é dólar e Stripe)
#
# Lê ..\landing Impasto\index.html (não altera nada lá), troca textos, preços e links e grava index.html aqui.
# Se algum trecho da página BR mudar e o gerador não achar o texto, ele para e mostra qual foi.
# Preços, pixel e Clarity: mexa só em CONFIG abaixo e gere de novo.
# Os preços COBRADOS ficam em api/_ofertas.js (o servidor nunca confia no navegador): mude nos dois lugares.
import re, sys, os, io

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
BR = os.path.join(RAIZ, '..', 'landing Impasto', 'index.html')

CONFIG = {
    'site': 'https://us.vesprowallpapers.com',  # endereço oficial desta landing (canonical, og:url, imagem de compartilhamento)
    'metaPixelId': '1665089428567245',   # pixel do Meta desta página (vazio = sem pixel)
    'clarityId': 'yyby7xt2qu',           # Microsoft Clarity desta página (vazio = sem Clarity)
    # checkout Stripe: as funções desta pasta (api/checkout.js) criam a compra na Stripe
    'completa': '/api/checkout?plan=complete',             # VESPRO™ Complete Collection · $9.90 (botão do card)
    'completaUpsell': '/api/checkout?plan=complete-offer',  # VESPRO™ Complete Collection (Special Offer) · $7.90 (pop-up)
    'essencial': '/api/checkout?plan=essential',            # VESPRO™ Essential Collection · $6.90 (pop-up, "no thanks")
    # preços que APARECEM na página (texto); os cobrados ficam em api/_ofertas.js
    'pEssencial': '$6.90', 'pCompleta': '$9.90', 'pOferta': '$7.90', 'pDiferenca': '$1',
    'vEssencial': '6.90', 'vCompleta': '9.90', 'vOferta': '7.90',
    'porWallpaper': 'That is less than 7 cents per wallpaper.',
}

html = io.open(BR, encoding='utf8').read()
erros = []

def troca(de, para, regex=False, todas=True):
    global html
    if regex:
        novo, n = re.subn(de, para, html, flags=re.S)
    else:
        n = html.count(de)
        novo = html.replace(de, para) if n else html
    if not n:
        erros.append(de[:100])
    html = novo

# texto entre tags: >texto<
def t(pt, en):
    troca('>' + pt + '<', '>' + en + '<')

# ---------- cabeçalho ----------
troca('<html lang="pt-BR">', '<html lang="en">')
troca('<!doctype html>\n', '<!doctype html>\n<!-- GERADO por _build/gerar.py a partir da landing BR. Não edite aqui: mude o gerador e rode "python _build/gerar.py". -->\n')
troca(r'<meta name="description" content="[^"]*" />', '<meta name="description" content="Exclusive wallpapers painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment." />', regex=True)
troca('<title>VESPRO | 75 Wallpapers em Pintura a Óleo</title>', '''<title>VESPRO | 75 Oil Painting Wallpapers</title>
<link rel="canonical" href="%(site)s/" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="VESPRO" />
<meta property="og:url" content="%(site)s/" />
<meta property="og:title" content="Turn your screen into a painting | VESPRO" />
<meta property="og:description" content="75 wallpapers painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment." />
<meta property="og:image" content="%(site)s/assets/og/vespro-en-1200x630.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />''' % CONFIG)
troca(r'window\.VESPRO_CONFIG = \{.*?\n\};', '''window.VESPRO_CONFIG = {
  metaPixelId: "%s",
  clarityId: "%s",
  checkout: {
    completa: "%s",         // VESPRO™ Complete Collection · $9.90 (card button)
    completaUpsell: "%s",   // VESPRO™ Complete Collection (Special Offer) · $7.90 (pop-up)
    essencial: "%s"         // VESPRO™ Essential Collection · $6.90 (pop-up, "no thanks")
  }
};''' % (CONFIG['metaPixelId'], CONFIG['clarityId'], CONFIG['completa'], CONFIG['completaUpsell'], CONFIG['essencial']), regex=True)
troca("content_name: 'Coleção de wallpapers', content_type: 'product', currency: 'BRL', value: 12.90", "content_name: 'VESPRO Essential Collection', content_type: 'product', currency: 'USD', value: %s" % CONFIG['vEssencial'])
troca("currency:'BRL'", "currency:'USD'")
troca("clarity('set', k, v); });", "clarity('set', k, v); }); clarity('set', 'funil', 'en');")
# checkout pelas funções daqui (link relativo /api/...): repassa as UTMs também nele
troca("if(!/^https?:/i.test(a.getAttribute('href')||'')) return;", "if(!/^(https?:|\\/api\\/)/i.test(a.getAttribute('href')||'')) return;")
# a Stripe não roda o pixel do Meta: o InitiateCheckout sai daqui, no clique (a compra sai na página de obrigado)
troca("// O checkout da Wiapy já dispara o InitiateCheckout oficial (mesmo pixel); aqui só um evento próprio do clique, para não duplicar\n      if(window.fbq) fbq('trackCustom','CliqueCheckout',",
      "// A Stripe não roda o pixel do Meta: o InitiateCheckout sai daqui; o Purchase sai na página de obrigado\n      if(window.fbq) fbq('track','InitiateCheckout',{value:parseFloat(a.dataset.value),currency:'USD',content_name:a.dataset.name});\n      if(window.fbq) fbq('trackCustom','CliqueCheckout',")

# ---------- 1. topo (headline: a mesma, só traduzida) ----------
t('Transforme sua tela em uma ', 'Turn your screen into a ')
t('pintura', 'painting')
troca('75 wallpapers em pintura a óleo impasto, feitos para ficar bonitos de verdade no notebook e no celular.<br>Textura, pinceladas e cores que fazem a tela parecer outra.',
      '75 wallpapers painted in impasto oil, made to look truly beautiful on your laptop and phone.<br>Texture, brushstrokes and colors that make your screen feel brand new.')
t('QUERO A COLEÇÃO POR R$ 12,90', 'GET THE COLLECTION FOR ' + CONFIG['pEssencial'])
t('Download na hora · Mac, Windows, iPhone e Android · pagamento único', 'Instant download · Mac, Windows, iPhone and Android · one-time payment')
t('Notebook', 'Laptop')
t('Celular', 'Phone')

# ---------- 2. galeria ----------
troca('Algumas das nossas <span class="font-serif italic font-normal">favoritas</span>', 'A few of our <span class="font-serif italic font-normal">favorites</span>')
troca('Aqui dá pra ter uma ideia do que tem dentro da coleção.<br>No site elas estão comprimidas. Quando você baixa, recebe tudo em resolução máxima.',
      'Here is a taste of what is inside the collection.<br>On the site they are compressed. When you download, you get everything at full resolution.')
troca('E essas são só algumas.<br>São 75 pinturas na Essencial e 150 na Completa.', 'And these are just a few.<br>75 paintings in the Essential and 150 in the Complete.')
t('QUERO VER TODAS', 'I WANT TO SEE THEM ALL')

# ---------- 3. frase revelada palavra por palavra (*palavra = destaque dourado) ----------
SPAN = '<span class="inline-block mr-[0.28em]"%s style="opacity: 0.15; color: hsl(var(--hero-subtitle));">%s</span>'
def frase(txt):
    out = []
    for w in txt.split(' '):
        if w == '<br>': out.append('<br>'); continue
        hl = w.startswith('*')
        out.append(SPAN % (' data-hl="1"' if hl else '', w.lstrip('*')))
    return ''.join(out)
FRASES = [
    'The idea was never to make “just another wallpaper”.',
    'Every piece is made to look like real *paint: thick brushstrokes, *texture, shadow, *light and plenty of *depth.',
    'The kind you look at twice because it feels like there is a painting inside the screen.',
    'And since we already spend most of the day looking at our laptop and phone... <br> it might as well be *beautiful.',
]
bloco = re.search(r'(<div class="text-center" data-word-reveal>)(.*?)(\n  </div>)', html, flags=re.S)
if not bloco: erros.append('data-word-reveal')
else:
    ps = re.findall(r'(<p class="[^"]*">)(.*?)(</p>)', bloco.group(2), flags=re.S)
    if len(ps) != len(FRASES): erros.append('frases: %d parágrafos' % len(ps))
    else:
        novo = bloco.group(2)
        for (a, meio, z), en in zip(ps, FRASES):
            novo = novo.replace(a + meio + z, a + frase(en) + z, 1)
        html = html.replace(bloco.group(2), novo, 1)

# ---------- 4. antes e depois ----------
troca('Muda mais do que <span class="font-serif italic font-normal">parece.</span>', 'It changes more than you <span class="font-serif italic font-normal">think.</span>')
troca('Arraste para o lado e compare.<br>De um lado, o wallpaper comum.<br>Do outro, uma das pinturas da coleção.',
      'Drag to the side and compare.<br>On one side, a regular wallpaper.<br>On the other, one of the paintings from the collection.')
t('Antes', 'Before')
t('Depois', 'After')
t('QUERO DEIXAR MINHA TELA ASSIM', 'I WANT MY SCREEN TO LOOK LIKE THIS')

# ---------- 5. o que vem ----------
troca('O que vem na <span class="font-serif italic font-normal">coleção</span>', 'What is in the <span class="font-serif italic font-normal">collection</span>')
t('75 artes', '75 artworks')
t('São pinturas em estilos e composições diferentes, todas seguindo a estética de óleo impasto.', 'Paintings in different styles and compositions, all with the impasto oil look.')
t('Tem arte mais escura, mais clara, clássica, abstrata e várias que ficam absurdas em tela grande.', 'Darker, lighter, classic, abstract and plenty that look incredible on a big screen.')
t('Tudo em 4K', 'All in 4K')
t('As versões para notebook vão em 3840 × 2160.', 'The laptop versions come in 3840 × 2160.')
t('Fica nítido em MacBook, notebook Windows e monitor.', 'Sharp on a MacBook, a Windows laptop or a monitor.')
t('Também tem versão para celular', 'Phone versions included')
t('As mesmas artes, adaptadas para tela vertical.', 'The same artworks, adapted for a vertical screen.')
t('Sem simplesmente cortar a imagem no meio.', 'Not just the image cut down the middle.')
t('Baixou, usou', 'Download and go')
t('Assim que o pagamento for aprovado, você já recebe o acesso.', 'As soon as your payment is approved, you get access.')
t('Os arquivos ficam separados por formato para não virar aquela bagunça de pasta.', 'Files are sorted by format, so your folders never turn into a mess.')

# ---------- 6. comunidade (sem as conversas em português) ----------
troca('Comunidade <span class="font-serif italic font-normal">Vespro</span>', 'The Vespro <span class="font-serif italic font-normal">community</span>')
troca('Gente que já trocou as telas e manda foto do resultado.<br>Mandou a sua, ela entra aqui no mural.', 'People who have already upgraded their screens and sent us a photo.<br>Send yours and it goes up on the wall.')
t('Foto de cliente', 'Customer photo')
# mural, 2ª fileira: em vez de tirar as conversas em português (como na za), usa as versões traduzidas
# da landing inglesa antiga (assets/depoimentos/chat-*.webp, com o aviso "Translated from Portuguese" na imagem)
CHATS = {  # depoimento BR -> (arquivo EN, largura, altura, texto alternativo)
    '1': ('chat-1', 1141, 1240, 'WhatsApp conversation: a customer shares a photo of their laptop with the wallpaper and says they love it'),
    '2': ('chat-2', 1197, 1160, 'WhatsApp conversation: a customer says their PC looks much better and praises the wallpapers'),
    '4': ('chat-3', 952, 1213, 'Instagram conversation: a customer shares a video of their new wallpaper and says it looks amazing'),
    '6': ('chat-4', 949, 1658, 'Instagram conversation: a customer shares their setup and calls it the best wallpaper ever'),
    '5': ('chat-5', 955, 1647, 'Instagram conversation: a customer asks how the wallpapers are delivered and shares their laptop lock screen'),
}
def _chat(m):
    arq, w, h, alt = CHATS[m.group(2)]
    da = ' data-alt="%s"' % alt if m.group(3) else ''
    return '%s%.4f;"><img data-src="assets/depoimentos/%s.webp?v=en1" alt=""%s width="%d" height="%d"' % (m.group(1), w / h, arq, da, w, h)
# fora: depoimento-4 (vídeo com rosto que parece personagem) e depoimento-5 (diz que a entrega é por e-mail; aqui é pela área de membros)
html, n_fora = re.subn(r'<div class="cm-item"(?: aria-hidden="true")?><div class="cm-card cm-chat" style="--r: [\d.]+;"><img data-src="assets/depoimentos/depoimento-[45]\.webp[^>]*></div></div>', '', html)
if n_fora < 2: erros.append('mural: tirar conversas 4 e 5 (%d)' % n_fora)
html, n_chat = re.subn(r'(<div class="cm-card cm-chat" style="--r: )[\d.]+;"><img data-src="assets/depoimentos/depoimento-(\d)\.webp\?v=wm1" alt=""( data-alt="[^"]*")? width="\d+" height="\d+"', _chat, html)
if n_chat < 5: erros.append('mural: conversas (%d)' % n_chat)
troca('Tirou foto da sua tela? Manda no WhatsApp que a gente coloca no mural.<br><span class="text-xs text-muted-foreground/70">Conversas e fotos reais de clientes (dados pessoais ocultados).</span>',
      'Took a photo of your screen? Send it to us on WhatsApp and we will add it to the wall.<br><span class="text-xs text-muted-foreground/70">Real customer photos and conversations (personal details hidden; chats translated from Portuguese).</span>')
t('QUERO A MINHA', 'I WANT MINE')

# ---------- 7. oferta ----------
troca('Escolha a sua <span class="font-serif italic font-normal">coleção</span>', 'Choose your <span class="font-serif italic font-normal">collection</span>')
troca('É pagamento único.<br>Sem assinatura, sem mensalidade e sem ficar cobrando todo mês.', 'It is a one-time payment.<br>No subscription, no monthly fee and no recurring charges.')
t('Coleção Essencial', 'Essential Collection')
t('Para quem só quer as artes e pronto.', 'For those who just want the art, simple as that.')
t('R$ 12,90', CONFIG['pEssencial'])
t('Pagamento único', 'One-time payment')
t('Versão 4K para notebook', '4K laptop version')
t('Versão para celular', 'Phone version')
t('Mac, Windows, iPhone e Android', 'Mac, Windows, iPhone and Android')
t('Download imediato', 'Instant download')
t('Acesso vitalício', 'Lifetime access')
t('7 dias de garantia', '7-day guarantee')
t('QUERO A ESSENCIAL', 'GET THE ESSENTIAL')
t('Mais escolhida', 'Most popular')
t('Coleção Completa', 'Complete Collection')
t('Para quem quer ficar com o acervo todo.', 'For those who want the whole collection.')
t('Você recebe as artes da Essencial e também as outras versões e formatos que fizemos.', 'You get every Essential artwork plus all the other versions and formats we made.')
t('150 wallpapers em 4K', '150 wallpapers in 4K')
t('Versões originais + variações exclusivas', 'Original versions + exclusive variations')
t('Celular e notebook', 'Phone and laptop')
t('Tela de bloqueio', 'Lock screen')
t('Guia para trocar o wallpaper automaticamente', 'Guide to change your wallpaper automatically')
t('Atualizações toda semana', 'Weekly updates')
t('30 dias de garantia', '30-day guarantee')
t('R$ 21,90', CONFIG['pCompleta'])
t('Dá menos de 15 centavos por wallpaper.', CONFIG['porWallpaper'])
t('QUERO A COLEÇÃO COMPLETA', 'GET THE COMPLETE COLLECTION')
t('Compra segura · acesso liberado na hora', 'Secure checkout · instant access')
t('Se baixar e sentir que não era o que imaginava, é só pedir o reembolso dentro da garantia.', 'If you download it and it is not what you expected, just ask for a refund within the guarantee period.')
troca('data-value="21.90" data-name="Coleção Completa"', 'data-value="%s" data-name="Complete Collection"' % CONFIG['vCompleta'])
troca('data-value="17.90" data-name="Coleção Completa (upsell)"', 'data-value="%s" data-name="Complete Collection (special offer)"' % CONFIG['vOferta'])
troca('data-value="12.90" data-name="Coleção Essencial"', 'data-value="%s" data-name="Essential Collection"' % CONFIG['vEssencial'])
troca(r'href="https://pay\.wiapy\.com/[^"]*"', 'href="#oferta"', regex=True)

# ---------- pop-up ----------
troca('aria-label="Fechar"', 'aria-label="Close"')
t('Antes de continuar...', 'Before you continue...')
t('Você escolheu a coleção de R$ 12,90.', 'You picked the %s collection.' % CONFIG['pEssencial'])
troca('Mas por mais R$ 5, dá para levar a <span class="font-serif italic font-normal">Completa</span>.', 'But for just %s more, you can take the <span class="font-serif italic font-normal">Complete</span>.' % CONFIG['pDiferenca'])
t('Além das 75 artes, você recebe:', 'On top of the 75 artworks, you get:')
t('150 wallpapers no total', '150 wallpapers in total')
t('Versões extras das pinturas', 'Extra versions of the paintings')
t('Telas de bloqueio', 'Lock screens')
t('Guia de troca automática', 'Auto-change guide')
t('Hoje, R$ 17,90', 'Today, ' + CONFIG['pOferta'])
t('Só R$ 5 a mais que a coleção que você escolheu.', 'Only %s more than the collection you picked.' % CONFIG['pDiferenca'])
t('SIM, QUERO A COMPLETA', 'YES, I WANT THE COMPLETE')
t('não, quero ficar com a Essencial', 'no thanks, I will stick with the Essential')

# ---------- 8. FAQ ----------
troca('Ainda na <span class="font-serif italic font-normal">dúvida?</span>', 'Still <span class="font-serif italic font-normal">unsure?</span>')
t('Como eu recebo os wallpapers?', 'How do I get the wallpapers?')
t('Na hora. Assim que o pagamento é aprovado, você recebe o acesso para baixar tudo imediatamente, direto no seu aparelho. Sem espera e sem frete.', 'Instantly. As soon as your payment is approved, you get access to download everything straight to your device. No waiting and no shipping.')
t('Funciona no meu celular e no computador?', 'Does it work on my phone and computer?')
t('Sim. Cada wallpaper vem em versão vertical para celular (iPhone e Android) e em versão horizontal em 4K para Mac, Windows e notebook.', 'Yes. Every wallpaper comes in a vertical version for phones (iPhone and Android) and a horizontal 4K version for Mac, Windows and laptops.')
t('É pagamento único ou tem mensalidade?', 'Is it a one-time payment or a subscription?')
t('Pagamento único. Você paga uma vez e tem acesso vitalício, sem assinatura e sem cobranças recorrentes.', 'A one-time payment. You pay once and get lifetime access, with no subscription and no recurring charges.')
t('Qual a diferença entre a Coleção Essencial e a Completa?', 'What is the difference between the Essential and the Complete Collection?')
t('A Essencial traz 75 wallpapers em 4K. A Completa traz o dobro (150), com cada pintura também em versão Dourada, formatos ultrawide, iPad e tela de bloqueio, além de bônus e garantia estendida.', 'The Essential has 75 wallpapers in 4K. The Complete has twice as many (150), with every painting also in a Gold version, plus ultrawide, iPad and lock screen formats, bonuses and an extended guarantee.')
t('E se eu não gostar?', 'What if I do not like it?')
t('Você tem garantia. Se não curtir por qualquer motivo, é só pedir o reembolso dentro do prazo e devolvemos 100% do valor. O risco é todo nosso.', 'You are covered by our guarantee. If you are not happy for any reason, just ask for a refund within the guarantee period and we will give you 100% of your money back. All the risk is on us.')

# ---------- rodapé e barra fixa ----------
troca('aria-label="VESPRO — voltar ao topo"', 'aria-label="VESPRO, back to top"')
t('© 2026 VESPRO. Todos os direitos reservados.', '© 2026 VESPRO. All rights reserved.')
t('Privacidade', 'Privacy')
t('Termos', 'Terms')
t('Contato', 'Contact')
t('75 wallpapers em 4K', '75 wallpapers in 4K')
t('a partir de R$&nbsp;12,90', 'from ' + CONFIG['pEssencial'])
t('QUERO A COLEÇÃO', 'GET THE COLLECTION')

# ---------- textos alternativos das imagens ----------
ALTS = {
    'Cliente com o wallpaper do gato em dois monitores': 'Customer with the cat wallpaper on two monitors',
    'Cliente com wallpaper Vespro em preto e branco no notebook': 'Customer with a black and white Vespro wallpaper on a laptop',
    'Cliente com wallpaper Vespro na tela do tablet': 'Customer with a Vespro wallpaper on a tablet',
    'Cliente com wallpaper Vespro na área de trabalho do notebook': 'Customer with a Vespro wallpaper on a laptop desktop',
    'Cliente com wallpaper Vespro no notebook sobre a mesa': 'Customer with a Vespro wallpaper on a laptop on the desk',
    'Cliente com wallpaper Vespro no setup de dois monitores': 'Customer with a Vespro wallpaper on a two monitor setup',
    'Cliente com wallpapers Vespro em três monitores': 'Customer with Vespro wallpapers on three monitors',
    'Monitor e notebook com o wallpaper padrão de fábrica': 'Monitor and laptop with the default wallpaper',
    'O mesmo monitor e notebook com uma pintura a óleo impasto da VESPRO': 'The same monitor and laptop with a VESPRO impasto oil painting',
    'Prévia de wallpaper impasto para celular': 'Impasto wallpaper preview for phone',
    'Prévia de wallpaper impasto para notebook': 'Impasto wallpaper preview for laptop',
}
for pt, en in ALTS.items():
    troca('"%s"' % pt, '"%s"' % en)

# ---------- artes sem pessoas famosas nem personagens (regra da marca para o site) ----------
# A página BR usa algumas; aqui elas são trocadas por outras do mesmo banco (mesmos tamanhos e nomes de arquivo).
TROCA_ARTES = {
    ('desktop', '02'): '16',  # ator famoso (Scarface) -> snowboarder nas montanhas
    ('desktop', '12'): '03',  # nota de 100 dólares com Benjamin Franklin -> lancha na Riviera
    ('desktop', '50'): '43',  # dois atores no navio (cena de filme) -> jet ski
    ('desktop', '54'): '09',  # "Money talks" com o rosto do Franklin -> carro e cavalo
    ('celular', '02'): '15',  # ator famoso (versão de celular) -> snowboarder
    ('celular', '11'): '08',  # Franklin (versão de celular) -> almoço na Riviera
}
# foto de cliente com o mesmo ator na tela: sai do mural (as cópias de repetição do carrossel também)
troca(r'<div class="cm-item"(?: aria-hidden="true")?><div class="cm-card cm-photo" style="--r: [\d.]+;"><img data-src="assets/comunidade/cliente-notebook-56\.webp[^>]*>(?:(?!<div class="cm-item").)*?Customer photo</span></div></div></div>', '', regex=True)
for (pasta, de), para in TROCA_ARTES.items():
    troca(r'(assets/%s/(?:[a-z0-9]+/)?)%s(\.webp)' % (pasta, de), r'\g<1>%s\2' % para, regex=True)

# ---------- moeda local (aproximação) ----------
# Os preços ficam em dólar; embaixo dos principais aparece "≈ valor" na moeda do visitante (país pelo /api/geo da Vercel).
# Na Stripe, a cobrança pode sair na moeda local se o "Adaptive Pricing" estiver ligado no painel.
troca('</body>', '''<script>
/* Moeda local: só uma aproximação embaixo dos preços em dólar. Sem cotação, nada muda. ?c=gb força o país. */
(function(){
  try{
    var c=new URLSearchParams(location.search).get('c')||'';
    fetch('/api/geo'+(/^[a-z]{2}$/i.test(c)?'?c='+c.toLowerCase():'')).then(function(r){return r.ok?r.json():null;}).then(function(d){
      if(!d||!d.currency||d.currency==='USD'||!d.rates||!d.rates[d.currency]) return;
      var rate=d.rates[d.currency], fmt;
      try{ fmt=new Intl.NumberFormat(navigator.language||'en',{style:'currency',currency:d.currency,maximumFractionDigits:rate>=50?0:2}); }catch(e){ return; }
      document.querySelectorAll('#oferta p, #upsell p').forEach(function(p){
        if(p.children.length||p.getAttribute('data-cur')) return;
        var m=p.textContent.trim().match(/^(?:Today, )?\\$(\\d+\\.\\d\\d)$/); if(!m) return;
        p.setAttribute('data-cur','1');
        var s=document.createElement('span'); s.className='block text-sm text-muted-foreground font-normal tracking-normal mt-1';
        s.textContent='\\u2248 '+fmt.format(parseFloat(m[1])*rate); p.appendChild(s);
      });
      if(window.clarity) clarity('set','moeda',d.currency);
    }).catch(function(){});
  }catch(e){}
})();
</script>
</body>''')

if erros:
    print('NÃO ENCONTRADO na página BR (o gerador parou, nada foi gravado):')
    for e in erros: print('  -', e)
    sys.exit(1)

# sobras em português (aviso, não para)
corpo = re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->', '', html[html.find('<body'):], flags=re.S)
sobras = [s.strip() for s in re.split(r'<[^>]+>', corpo) if re.search(r'[ãõçáéíóúê]|\bque\b|\bpara\b|\bvocê\b', s)]
if sobras:
    print('Atenção, texto que parece português:', sobras[:20])

io.open(os.path.join(RAIZ, 'index.html'), 'w', encoding='utf8', newline='\n').write(html)
print('index.html gerado (%d KB)' % (len(html.encode('utf8')) // 1024))
