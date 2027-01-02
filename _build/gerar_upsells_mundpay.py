# -*- coding: utf-8 -*-
"""Páginas de upsell e downsell dos EUA com os botões da MUNDPAY (compra com 1 clique).

Lê complete-archive/index.html e collections/index.html (as fontes da KashPay) e gera:
  complete-archive/<versão>-mp/index.html   e   collections/<versão>-mp/index.html
Não mexe nas páginas da KashPay. Rodar de novo sempre que as fontes mudarem:
  python -X utf8 _build/gerar_upsells_mundpay.py

Os códigos são os das estratégias criadas na Mundpay em 30/12/2026 (produto > Upsells > Ver instalação).
"""
import io, json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGAMENTO = "https://checkout.mundpay.com/upsell-payment?l="
SCRIPT = '<script src="https://upsell.mundpay.com/link.js" defer></script>'

UPSELL = {
    "essential-mp": {"comprou": "Essential Collection", "pagou": "9.90", "preco": "34.90", "total": "37.90",
                     "mundpay": "01a2ca04-cad8-73c0-bc7a-ac1e144ff987"},
    "complete-offer-mp": {"comprou": "Complete Collection", "pagou": "14.90", "preco": "29.90", "total": "37.90",
                          "mundpay": "01a2ca02-d7b3-7149-9141-89c4a070a6ad"},
    "complete-mp": {"comprou": "Complete Collection", "pagou": "17.90", "preco": "25.90", "total": "37.90",
                    "mundpay": "01a2ca06-26e0-709c-8a88-e7316afed900"},
}
DOWNSELL = {
    "essential-mp": {"preco": "19.90", "mundpay": "01a2ca05-30fa-7319-bda0-0842f1f579e0"},
    "complete-offer-mp": {"preco": "16.90", "mundpay": "01a2ca03-f561-7192-a57f-e94cd78edb4e"},
    "complete-mp": {"preco": "14.90", "mundpay": "01a2ca06-71a1-7084-aa87-c6d41ebd2978"},
}


def troca(h, de, para, n=1):
    if h.count(de) != n:
        sys.exit("PAREI: esperava %d vez(es) e achei %d: %s" % (n, h.count(de), de[:90]))
    return h.replace(de, para)


def limpa(h, pasta):
    """Só pintura sem personagem, sem pessoa real e sem marca (pedido da análise da Mundpay em 31/12/2026), e sem a coleção Movies."""
    for velho, k in (("polo-nuvem", 1), ("relogio-9-5", 2), ("no-risk-no-story", 3)):
        h = re.sub(r'%s-400\.webp\?v=lg2"([^>]*?)height="22[35]"' % velho, r'mp-exclusiva-%d-400.webp?v=1"\1height="225"' % k, h)
    h = troca(h, '<script defer src="../assets/natal/neve.js?v=2"></script>\n', "")
    # uma foto de cliente só, parada (as outras mostram personagem ou marca)
    h, n = re.subn(r'<div class="setups-trilho">.*?</div>', '<div class="setups-trilho" style="animation:none;width:auto;justify-content:center">\n      <img src="../assets/comunidade/setup-cliente-luz.webp" alt="Customer with a VESPRO wallpaper on a two monitor setup" width="900" height="675">\n    </div>', h, flags=re.S)
    if n != 1:
        sys.exit("PAREI: fotos de clientes")
    if pasta == "complete-archive":
        return troca(h, "capa-vip-en-720.webp", "mp-capa-vip-720.webp?v=1")
    h = troca(h, "collections-cover-720.webp?v=lg2", "mp-capa-collections-720.webp?v=1")
    h = re.sub(r"members-exclusives(-poster\.webp|\.mp4)\?v=\d+", r"mp-members-exclusives\1?v=1", h)
    # Movies fora: a lista, as contas e as frases que diziam "tudo o que já saiu"
    h, n = re.subn(r"[ \t]*<li>(?:(?!</li>).)*VESPRO Movies(?:(?!</li>).)*</li>\n", "", h)
    if n != 2:
        sys.exit("PAREI: Movies %d" % n)
    h = troca(h, "You get everything VESPRO™ has released that is not yours yet. The only thing left out is the collections still to come: those belong to VIP Access.",
              "You get the ones on this list that are not yours yet, all at once. The collections still to come belong to VIP Access.")
    h = troca(h, "Everything released so far, without VIP access to the next ones.", "Three collections and the exclusives, without VIP access to the next ones.")
    h = troca(h, "More than 600 oil paintings, all at once", "More than 400 wallpapers, all at once")
    h = troca(h, "You keep your collection, plus every other one already released and the 200+ that stay off the site.", "You keep your collection, plus the ones on this list and the 200+ that stay off the site.")
    h = troca(h, "<b>US$49.60</b>", "<b>US$37.70</b>")  # 17.90 + 9.90 + 9.90
    return h


# Primeiro script da página, antes do pixel, do Clarity e do Trackify: no endereço só ficam os parâmetros de campanha.
# A lista é a mesma que o link.js da Mundpay lê (conferida em 02/01/2027), mais "de", que escolhe a versão da página.
# Se a Mundpay mudar o link.js, conferir a lista de novo.
LIMPA_ENDERECO = """<script>
/* Only campaign parameters stay in the address, before any analytics script reads it. */
(function(){
  try{
    var u=new URL(location.href), tirou=false, ok=/^(utm_\\w+|gclid|gbraid|wbraid|fbclid|msclkid|ttclid|twclid|yclid|ref|referrer|campaign_id|adset_id|ad_id|source|src|clickid|mund_lang|currency|de)$/i;
    Array.from(u.searchParams.keys()).forEach(function(k){ if(!ok.test(k)){ u.searchParams.delete(k); tirou=true; } });
    if(!/^(#[\\w-]*)?$/.test(u.hash)){ u.hash=""; tirou=true; }
    if(tirou) history.replaceState(history.state,"",u.pathname+u.search+u.hash);
  }catch(e){}
})();
</script>
"""


def da_versao(pagina, pasta, v, d):
    """O HTML já sai com os valores da versão: quem lê a página sem rodar o script (a análise da Mundpay, por exemplo) vê os preços certos."""
    h = re.sub(r"(<span data-preco>)[\d.]+(</span>)", lambda m: m.group(1) + d["preco"] + m.group(2), pagina)
    for campo in ("comprou", "pagou", "preco", "total"):
        if campo in d:
            h = re.sub(r'(data-cr="%s">)[^<]*(<)' % campo, lambda m: m.group(1) + d[campo] + m.group(2), h)
    h, n = re.subn(r'(window\.UPSELL = \{\n\s*preco: ")[\d.]+(")', lambda m: m.group(1) + d["preco"] + m.group(2), h)
    # fora da tabela de versões, nenhum preço de outra versão pode sobrar
    fora = re.sub(r"window\.VERSOES = \{.*?\n\};", "", h, flags=re.S)
    outros = {"34.90", "29.90", "25.90", "19.90", "16.90", "14.90"} - {d["preco"]}
    sobra = [x for x in sorted(outros) if x in fora]
    if n != 1 or sobra:
        sys.exit("PAREI em %s/%s: preço de outra versão no HTML %s" % (pasta, v, sobra))
    return h


def gerar(pasta, dados, eventos):
    h = io.open(os.path.join(RAIZ, pasta, "index.html"), encoding="utf-8").read()
    h = limpa(h, pasta)
    h = re.sub(r"window\.VERSOES = \{.*?\n\};", lambda m: "window.VERSOES = " + json.dumps(dados, indent=2, ensure_ascii=False) + ";", h, count=1, flags=re.S)
    h = troca(h, "u.kashpay = v.kashpay;", "u.mundpay = v.mundpay;")
    h = troca(h, '<script src="https://checkout.kashpay.com.br/scripts/upsell-processor.js"></script>', SCRIPT)
    # comentários e campo que falavam da KashPay
    h = re.sub(r"[ \t]*kashpay: \"\",?\n", "", h)
    h = re.sub(r"(membros: \"[^\"]+\",)[^\n]*", r"\1", h)
    h = re.sub(r"/\* =+ ONE VERSION PER KASHPAY FUNNEL.*?\*/\n", "/* One version per main product (Mundpay). mundpay = code of the strategy: product > Upsells > Ver instalação. */\n", h, flags=re.S)
    h = re.sub(r"/\* preco = what the customer pays; kashpay = [^\n]*\*/\n", "/* preco = what the customer pays; mundpay = code of the strategy: product > Upsells > Ver instalação. */\n", h)
    h = re.sub(r"\n[^\n]*// who declines goes to the downsell of the same version[^\n]*", "", h)
    h = h.replace("Downsell (USA, KashPay)", "Downsell (USA, Mundpay)").replace("Upsell (USA, KashPay)", "Upsell (USA, Mundpay)")
    # os dois botões viram links da Mundpay (o script dela completa o endereço)
    h = re.sub(r'<button type="button" class="btn" id="quero" style="([^"]*)">(.*?)</button>',
               r'<a class="btn" id="quero" href="#" style="\1;text-align:center">\2</a>', h, count=1, flags=re.S)
    h = re.sub(r'<button type="button" class="recusar" id="recusar" style="([^"]*)">(.*?)</button>',
               r'<a class="recusar" id="recusar" href="#" style="\1">\2</a>', h, count=1, flags=re.S)
    ini = h.index("  // KashPay one-click")
    fim = h.index("})();\n</script>", ini)
    clique, recusa, conteudo, clar1, clar2 = eventos
    h = h[:ini] + """  // Mundpay one-click: link.js finds these two links and completes the address. Accept and decline destinations are set in Mundpay.
  // link.js marks a valid link with "mps_s". No mark (script blocked, offer not active): the buyer goes to the members area, never to an error.
  var cod=(u.mundpay||"").trim(), quero=document.getElementById('quero'), recusar=document.getElementById('recusar'), base="%s";
  quero.href=cod?base+cod:u.membros;
  recusar.href=cod?base+cod+"&action=decline":u.membros;
  function semOferta(a,e){ if(a.href.indexOf("mps_s=")<0){ e.preventDefault(); location.href=u.membros; } }
  quero.addEventListener('click',function(e){
    semOferta(quero,e);
    if(window.fbq) fbq("trackCustom","%s",{content_name:"%s",currency:"USD",value:parseFloat(u.preco)});
    if(window.clarity) clarity("event","%s");
    setTimeout(function(){ quero.textContent='Processing...'; },0);
  });
  recusar.addEventListener('click',function(e){
    semOferta(recusar,e);
    if(window.fbq) fbq("trackCustom","%s");
    if(window.clarity) clarity("event","%s");
  });
""" % (PAGAMENTO, clique, conteudo, clar1, recusa, clar2) + h[fim:]
    sobra = [s for s in ("kashpay", "acceptUpsell", "declineUpsell") if s in h.lower() or s in h]
    if sobra or 'id="quero" href' not in h or 'id="recusar" href' not in h:
        sys.exit("PAREI em %s: sobras %s" % (pasta, sobra))
    h, n = re.subn(r"<!-- =+ CONFIGURA.*?-->\n", lambda m: LIMPA_ENDERECO, h, count=1, flags=re.S)
    if n != 1 or h.index("<script") != h.index(LIMPA_ENDERECO):
        sys.exit("PAREI em %s: a limpeza do endereço precisa ser o primeiro script" % pasta)
    pagina = re.sub(r"(?<![./\w])\.\./", "../../", h)
    sobra = [x for x in ("Movies", "films", "polo-nuvem", "relogio-9-5", "no-risk", "3-monitores", "cliente-gato", "neve.js", "49.60", "600 oil") if x in pagina]
    arq = [x for x in re.findall(r"\.\./\.\./(assets/[\w./-]+)", pagina) if not os.path.exists(os.path.join(RAIZ, x))]
    if sobra or arq:
        sys.exit("PAREI em %s: sobras %s, arquivos que não existem %s" % (pasta, sobra, arq))
    for v, d in dados.items():
        os.makedirs(os.path.join(RAIZ, pasta, v), exist_ok=True)
        io.open(os.path.join(RAIZ, pasta, v, "index.html"), "w", encoding="utf-8", newline="\n").write(da_versao(pagina, pasta, v, d))
    print(pasta, "ok:", ", ".join(dados))


gerar("complete-archive", UPSELL, ("CliqueUpsell", "RecusouUpsell", "VESPRO Complete Archive", "clique_upsell", "recusou_upsell"))
gerar("collections", DOWNSELL, ("CliqueDownsell", "RecusouDownsell", "VESPRO Collections + 200 Exclusives", "clique_downsell", "recusou_downsell"))
