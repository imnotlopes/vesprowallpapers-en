# -*- coding: utf-8 -*-
"""Aviso de cookies nos sites da Europa (uk, de, fr, es, it).

Rode por último, depois dos geradores e do medicao.py:  python _build/cookies.py
Pode rodar quantas vezes quiser: o bloco antigo é trocado pelo novo, nunca duplica.

- Nenhum rastreador (Meta, Clarity, Google Analytics, Trackify) carrega antes de a pessoa aceitar. Eles ficam na página
  como <script type="text/plain" data-cookies="..."> e só viram script de verdade depois do sim.
- Categorias: "estatistica" (Google Analytics, Clarity) e "anuncios" (Meta). O Trackify faz as duas coisas: exige as duas.
- A escolha fica 6 meses no cookie vespro_cookies (e1a1 = tudo, e0a0 = nada). Quem muda de ideia usa o link do rodapé.
- Rastreador novo em página da Europa: marcar aqui, senão este script para com erro.
"""
import io, json, os, re, sys
RAIZ = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
INI, FIM = '<!-- Aviso de cookies -->', '<!-- /Aviso de cookies -->'
RASTREADORES = r'connect\.facebook\.net|clarity\.ms/tag|googletagmanager\.com|lopezads\.workers\.dev'

T = {
 'uk': dict(titulo='Your choice on cookies',
  texto='We’d like to use cookies to understand how the site is used and which ads bring people here. That involves Google, Microsoft and Meta. Nothing runs until you accept.',
  aceitar='Accept all', recusar='Reject all', escolher='Choose', salvar='Save my choice', link='Cookie settings',
  sempre='Always on',
  n='Necessary', nt='Remember this choice and make the purchase work.',
  e='Statistics', et='Google Analytics and Microsoft Clarity: pages visited, clicks and recordings of how the page is used. Kept for up to 2 years.',
  a='Advertising', at='Meta Pixel (Facebook and Instagram): shows which ads lead to a purchase and helps us show our ads to you. Kept for up to 90 days.',
  t='With both on, we also use Trackify, our own tool, to link a visit to the ad it came from. Kept for up to 1 year.',
  m='You can change your mind at any time in “Cookie settings”, at the bottom of the page.'),
 'de': dict(titulo='Deine Wahl bei Cookies',
  texto='Wir möchten Cookies nutzen, um zu verstehen, wie die Seite verwendet wird und welche Anzeigen Besucher bringen. Daran sind Google, Microsoft und Meta beteiligt. Ohne deine Zustimmung läuft nichts davon.',
  aceitar='Alle akzeptieren', recusar='Alle ablehnen', escolher='Auswählen', salvar='Auswahl speichern', link='Cookie-Einstellungen',
  sempre='Immer aktiv',
  n='Notwendig', nt='Speichern diese Auswahl und ermöglichen den Kauf.',
  e='Statistik', et='Google Analytics und Microsoft Clarity: besuchte Seiten, Klicks und Aufzeichnungen der Nutzung. Speicherdauer bis zu 2 Jahre.',
  a='Werbung', at='Meta Pixel (Facebook und Instagram): zeigt, welche Anzeigen zu einem Kauf führen, und hilft, dir unsere Anzeigen zu zeigen. Speicherdauer bis zu 90 Tage.',
  t='Sind beide aktiv, nutzen wir auch Trackify, unser eigenes Tool, um einen Besuch der Anzeige zuzuordnen. Speicherdauer bis zu 1 Jahr.',
  m='Du kannst deine Wahl jederzeit unten auf der Seite unter „Cookie-Einstellungen“ ändern.'),
 'fr': dict(titulo='Votre choix sur les cookies',
  texto='Nous aimerions utiliser des cookies pour comprendre comment le site est utilisé et quelles publicités amènent des visiteurs. Google, Microsoft et Meta y participent. Rien ne s’active sans votre accord.',
  aceitar='Tout accepter', recusar='Tout refuser', escolher='Choisir', salvar='Enregistrer le choix', link='Gérer les cookies',
  sempre='Toujours actifs',
  n='Nécessaires', nt='Gardent ce choix en mémoire et permettent l’achat.',
  e='Statistiques', et='Google Analytics et Microsoft Clarity : pages visitées, clics et enregistrements de la navigation. Conservés jusqu’à 2 ans.',
  a='Publicité', at='Pixel Meta (Facebook et Instagram) : montre quelles publicités mènent à un achat et aide à vous montrer les nôtres. Conservé jusqu’à 90 jours.',
  t='Si les deux sont activés, nous utilisons aussi Trackify, notre propre outil, pour relier une visite à sa publicité. Conservé jusqu’à 1 an.',
  m='Vous pouvez changer d’avis à tout moment avec « Gérer les cookies », en bas de la page.'),
 'es': dict(titulo='Tú decides sobre las cookies',
  texto='Nos gustaría usar cookies para entender cómo se usa la web y qué anuncios traen visitas. Participan Google, Microsoft y Meta. Nada se activa sin tu permiso.',
  aceitar='Aceptar todas', recusar='Rechazar todas', escolher='Elegir', salvar='Guardar mi elección', link='Configurar cookies',
  sempre='Siempre activas',
  n='Necesarias', nt='Recuerdan esta elección y permiten la compra.',
  e='Estadísticas', et='Google Analytics y Microsoft Clarity: páginas visitadas, clics y grabaciones del uso de la página. Se conservan hasta 2 años.',
  a='Publicidad', at='Píxel de Meta (Facebook e Instagram): muestra qué anuncios llevan a una compra y ayuda a mostrarte los nuestros. Se conserva hasta 90 días.',
  t='Con las dos activas, también usamos Trackify, nuestra propia herramienta, para relacionar una visita con su anuncio. Se conserva hasta 1 año.',
  m='Puedes cambiar de opinión cuando quieras en «Configurar cookies», al final de la página.'),
 'it': dict(titulo='Scegli tu sui cookie',
  texto='Vorremmo usare i cookie per capire come viene usato il sito e quali annunci portano visite. Partecipano Google, Microsoft e Meta. Niente si attiva senza il tuo consenso.',
  aceitar='Accetta tutti', recusar='Rifiuta tutti', escolher='Scegli', salvar='Salva la scelta', link='Impostazioni cookie',
  sempre='Sempre attivi',
  n='Necessari', nt='Ricordano questa scelta e permettono l’acquisto.',
  e='Statistiche', et='Google Analytics e Microsoft Clarity: pagine visitate, clic e registrazioni della navigazione. Conservati fino a 2 anni.',
  a='Pubblicità', at='Pixel di Meta (Facebook e Instagram): mostra quali annunci portano a un acquisto e aiuta a mostrarti i nostri. Conservato fino a 90 giorni.',
  t='Con entrambi attivi usiamo anche Trackify, un nostro strumento, per collegare una visita al suo annuncio. Conservato fino a 1 anno.',
  m='Puoi cambiare idea quando vuoi da “Impostazioni cookie”, in fondo alla pagina.'),
}

CSS = """<style>
#vck{position:fixed;left:24px;bottom:24px;z-index:95;box-sizing:border-box;width:420px;max-width:calc(100% - 24px);max-height:calc(100vh - 24px);overflow:auto;background:#0d1520;color:#fff;border:1px solid rgba(217,184,120,.35);border-radius:14px;padding:20px;box-shadow:0 18px 50px rgba(0,0,0,.55);font:400 14px/1.5 Inter,system-ui,sans-serif;text-align:left;letter-spacing:0}
#vck[hidden],#vck [hidden]{display:none!important}
#vck *{box-sizing:border-box}
#vck h2{font:italic 400 25px/1.15 "Instrument Serif",Georgia,serif;color:#fff;margin:0 0 8px;text-align:left;letter-spacing:0}
#vck p{font-size:14px;line-height:1.5;color:#d5dae0;margin:0 0 14px}
#vck .vb{display:grid;grid-template-columns:1fr 1fr;gap:10px}
#vck button{font:600 14px/1.2 Inter,system-ui,sans-serif;min-height:46px;padding:10px 8px;border-radius:10px;cursor:pointer;margin:0}
#vck .vs{background:#f4efe6;color:#0b0f15;border:1px solid #f4efe6}
#vck .vl{display:block;width:100%;min-height:44px;margin:4px 0 -10px;background:none;border:0;color:#d5dae0;font-weight:500;text-decoration:underline;text-underline-offset:3px}
#vck button:focus-visible,#vck input:focus-visible,#vck h2:focus-visible,.vck-link:focus-visible{outline:2px solid #d9b878;outline-offset:2px}
#vck h2:focus{outline:none}
#vck .vi{display:grid;grid-template-columns:1fr auto;gap:2px 12px;align-items:center;border-top:1px solid rgba(255,255,255,.12);padding:12px 0;margin:0}
#vck .vi b{font-weight:600;font-size:14px;color:#fff}
#vck .vi small{grid-column:1/-1;font-size:13px;line-height:1.45;color:#b9c0c8}
#vck .vi i{font-style:normal;font-size:12px;color:#b9c0c8}
#vck input{appearance:auto;-webkit-appearance:auto;width:22px;height:22px;margin:0;accent-color:#d9b878;cursor:pointer}
#vck .vn{font-size:13px;color:#b9c0c8}
.vck-link{background:none;border:0;padding:0;font:inherit;color:inherit;cursor:pointer}
footer:not([class]) .vck-link{display:block;margin:0 auto;padding:12px 16px;text-decoration:underline;text-underline-offset:3px}
@media (max-width:520px){#vck{left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));width:auto;max-width:none;padding:16px}#vck h2{font-size:23px}#vck p{margin-bottom:12px}}
</style>"""

JS = """<script>
(function(){
  var T = {textos}, NOME = 'vespro_cookies', fila = [], ex = null, caixa, voltar;
  var m = document.cookie.match(/(?:^|; )vespro_cookies=e([01])a([01])/);
  if (m) ex = { estatistica: m[1] === '1', anuncios: m[2] === '1' };
  var pode = function(t){ return !!ex && t.split(' ').every(function(x){ return ex[x]; }); };
  // liga os rastreadores liberados, na ordem da página
  var ligar = function(){
    [].forEach.call(document.querySelectorAll('script[type="text/plain"][data-cookies]'), function(v){
      if (!pode(v.getAttribute('data-cookies'))) return;
      var n = document.createElement('script');
      [].forEach.call(v.attributes, function(a){ if (a.name !== 'type' && a.name !== 'data-cookies') n.setAttribute(a.name, a.value); });
      n.text = v.text; v.parentNode.replaceChild(n, v);
    });
    fila = fila.filter(function(f){ if (!pode(f[0])) return true; try { f[1](); } catch(e) {} });
  };
  // apaga o que os rastreadores guardaram
  var limpar = function(){
    var d = location.hostname, raiz = d.split('.').slice(-2).join('.');
    document.cookie.split('; ').forEach(function(c){
      var n = c.split('=')[0];
      if (/^_ga|^_gid$|^_gcl/.test(n) || /^_cl(ck|sk)$/.test(n) ? ex.estatistica : /^_fb[pc]$/.test(n) ? ex.anuncios : /^rp_/.test(n) ? ex.estatistica && ex.anuncios : true) return;
      ['', '; domain=' + d, '; domain=.' + d, '; domain=.' + raiz].forEach(function(x){ document.cookie = n + '=; path=/; max-age=0' + x; });
    });
    try {
      Object.keys(localStorage).forEach(function(k){
        if (/^rp_/.test(k) && !(ex.estatistica && ex.anuncios) || /^(vespro_utms|multiFbc|lastExternalReferrer|lastExternalReferrerTime)$/.test(k) && !ex.anuncios)localStorage.removeItem(k);
      });
      if (!ex.estatistica) Object.keys(sessionStorage).forEach(function(k){ if (/^_cl/.test(k)) sessionStorage.removeItem(k); });
    } catch(e) {}
  };
  var gravar = function(e, a){
    var antes = ex; ex = { estatistica: e, anuncios: a };
    document.cookie = NOME + '=e' + (+e) + 'a' + (+a) + '; path=/; max-age=15552000; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : '');
    limpar(); fechar();
    // quem retira o aceite: recarrega para o rastreador que já estava rodando parar de verdade
    if (antes && (antes.estatistica && !e || antes.anuncios && !a)) { location.reload(); return; }
    ligar();
  };
  var fechar = function(){ if (caixa) caixa.hidden = true; if (voltar) { voltar.focus(); voltar = null; } };
  var montar = function(){
    caixa = document.createElement('div'); caixa.id = 'vck'; caixa.hidden = true;
    caixa.setAttribute('role', 'dialog'); caixa.setAttribute('aria-labelledby', 'vck-t');
    var item = function(k, t, x){ return '<label class="vi"><b>' + t + '</b>' + (k ? '<input type="checkbox" id="vck-' + k + '">' : '<i>' + T.sempre + '</i>') + '<small>' + x + '</small></label>'; };
    caixa.innerHTML = '<h2 id="vck-t" tabindex="-1">' + T.titulo + '</h2><p>' + T.texto + '</p>' +
      '<div id="vck-p" hidden>' + item('', T.n, T.nt) + item('e', T.e, T.et) + item('a', T.a, T.at) + '<p class="vn">' + T.t + ' ' + T.m + '</p></div>' +
      '<div class="vb"><button type="button" class="vs" id="vck-n">' + T.recusar + '</button><button type="button" class="vs" id="vck-s">' + T.aceitar + '</button></div>' +
      '<button type="button" class="vl" id="vck-c">' + T.escolher + '</button>';
    document.body.appendChild(caixa);
    var q = function(i){ return document.getElementById('vck-' + i); };
    q('s').onclick = function(){ gravar(true, true); };
    q('n').onclick = function(){ gravar(false, false); };
    q('c').onclick = function(){ if (q('p').hidden) detalhes(); else gravar(q('e').checked, q('a').checked); };
    caixa.addEventListener('keydown', function(e){ if (e.key === 'Escape' && ex) fechar(); });
  };
  var detalhes = function(){
    document.getElementById('vck-p').hidden = false; document.getElementById('vck-c').textContent = T.salvar;
    document.getElementById('vck-e').checked = !!ex && ex.estatistica; document.getElementById('vck-a').checked = !!ex && ex.anuncios;
  };
  window.vesproCookies = {
    pode: pode,
    quando: function(t, f){ if (pode(t)) f(); else fila.push([t, f]); },
    abrir: function(e){ voltar = e && e.currentTarget || null; if (!caixa) montar(); caixa.hidden = false; detalhes(); document.getElementById('vck-t').focus(); }
  };
  // na saída da página, os rastreadores ainda regravam cookies: limpa de novo ao abrir
  if (ex && !pode('estatistica anuncios')) limpar();
  ligar();
  var pronto = function(){
    [].forEach.call(document.querySelectorAll('.vck-link'), function(b){ b.addEventListener('click', window.vesproCookies.abrir); });
    if (!ex) { montar(); caixa.hidden = false; }
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', pronto); else pronto();
})();
</script>"""


def marcar(m):
    """Desliga o <script> de um rastreador até a pessoa aceitar."""
    attrs, corpo = m.group(1), m.group(2)
    tudo = attrs + corpo
    if 'type="text/plain"' in attrs or not re.search(RASTREADORES, tudo): return m.group(0)
    s = lambda cat, c, a=attrs: '<script type="text/plain" data-cookies="%s"%s>%s</script>' % (cat, a, c)
    if 'lopezads' in attrs: return s('estatistica anuncios', corpo)
    meta, cla, ga = 'connect.facebook.net' in corpo, 'clarity.ms/tag' in corpo, 'googletagmanager.com' in corpo
    if meta and cla:  # páginas de upsell: Meta e Clarity no mesmo script
        p = re.split(r'(?<=\}\)\(\);)\r?\n(?=\(function\(\)\{\r?\n  var c=)', corpo)
        if len(p) != 2 or 'clarity' in p[0] or 'fbq' in p[1]: sys.exit('ERRO: não consegui separar Meta e Clarity')
        return s('anuncios', p[0] + '\n') + '\n' + s('estatistica', '\n' + p[1])
    return s('anuncios' if meta else 'estatistica', corpo)


feitas = 0
for pais, t in T.items():
    for pasta, dirs, arqs in os.walk(os.path.join(RAIZ, pais)):
        if 'index.html' not in arqs: continue
        cam = os.path.join(pasta, 'index.html'); rel = os.path.relpath(cam, RAIZ).replace(os.sep, '/')
        with io.open(cam, encoding='utf-8', newline='') as f: h = f.read()
        nl = '\r\n' if '\r\n' in h else '\n'
        x = h.replace('\r\n', '\n')
        x = re.sub(re.escape(INI) + '.*?' + re.escape(FIM) + '\n', '', x, flags=re.S)
        x = re.sub(r'<button type="button" class="vck-link[^>]*>[^<]*</button>', '', x)
        x = re.sub(r'<script([^>]*)>(.*?)</script>', marcar, x, flags=re.S)
        # conexão antecipada e imagem de reserva do Meta falam com o Facebook antes do aceite
        x = re.sub(r'(<!-- Abre a conexão com o Meta[^\n]*\n)?(<link rel="preconnect" href="https://(connect\.facebook\.net|www\.facebook\.com)"[^>]*>\n)+', '', x)
        x = re.sub(r'<noscript><img[^>]*facebook\.com/tr[^>]*></noscript>\n?', '', x)
        # Clarity do medicao.py esperava o "load", que já passou quando a pessoa aceita
        x = x.replace("window.addEventListener('load', function(){ var s = document.createElement('script'); s.async = true; s.src = 'https://www.clarity.ms/tag/' + c; document.head.appendChild(s); });",
                      "var vai = function(){ var s = document.createElement('script'); s.async = true; s.src = 'https://www.clarity.ms/tag/' + c; document.head.appendChild(s); }; if (document.readyState === 'complete') vai(); else window.addEventListener('load', vai);")
        # origem do anúncio guardada no navegador por 7 dias: só com aceite (na própria visita o endereço basta)
        x = x.replace("if(any) localStorage.setItem(KEY, JSON.stringify({p:got, t:Date.now()}));",
                      "if(any) vesproCookies.quando('anuncios', function(){ localStorage.setItem(KEY, JSON.stringify({p:got, t:Date.now()})); });")
        # link para mudar de ideia, no rodapé
        i, j = x.rfind('<footer'), x.rfind('</footer>')
        if x.count('</head>') != 1 or i < 0: sys.exit('ERRO: cabeçalho ou rodapé em ' + rel)
        pe = x[i:j]
        k = pe.rfind('</a></div>')
        if k >= 0: pe = pe[:k + 4] + '<button type="button" class="vck-link text-muted-foreground text-sm hover:text-foreground transition-colors">' + t['link'] + '</button>' + pe[k + 4:]
        else: pe += '<button type="button" class="vck-link">' + t['link'] + '</button>'
        x = x[:i] + pe + x[j:]
        bloco = INI + '\n' + CSS + '\n' + JS.replace('{textos}', json.dumps(t, ensure_ascii=False)) + '\n' + FIM + '\n'
        x = x.replace('</head>', bloco + '</head>')
        # conferência: nada de rastreador ligado nem depois do bloco
        for a, c in re.findall(r'<script([^>]*)>(.*?)</script>', x, flags=re.S):
            if re.search(RASTREADORES, a + c) and 'data-cookies=' not in a: sys.exit('ERRO: rastreador ligado em ' + rel)
        fim = x.index('</head>')
        if 'data-cookies="' in x[fim:] or re.search(r'facebook\.(com|net)[^\n]*(preconnect|noscript)', x): sys.exit('ERRO: rastreador fora do lugar em ' + rel)
        if 'localStorage.setItem(KEY' in x and "vesproCookies.quando('anuncios'" not in x: sys.exit('ERRO: origem guardada sem aceite em ' + rel)
        novo = x.replace('\n', nl)
        if novo != h:
            with io.open(cam, 'w', encoding='utf-8', newline='') as f: f.write(novo)
        feitas += 1
print(feitas, 'páginas com aviso de cookies')
