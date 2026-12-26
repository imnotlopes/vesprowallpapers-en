"""Gera os e-mails da KashPay da ITÁLIA (euro, italiano com "tu") a partir do modelo da França (gerar_emails_fr.py).
Saída em it/. Acesso (funil "VESPRO IT: acesso", um passo por produto IT), abandono e recusa."""
import io, os

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "it")
os.makedirs(AQUI, exist_ok=True)
NB = "\u00a0"  # espaço inseparável entre o número e o €
IMG = {
    "essential": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1795807453681-koa7giwchc.jpg",
    "complete": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1795808056971-kb3d5gbd48a.jpg",
    "movies": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1796423314166-xhw7r6us3k.jpg",
    "movies-signature": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1796423321611-lrade8ao2on.jpg",
}
# it.vesprowallpapers.com ainda sem DNS: logo do us (trocar quando o it estiver no ar)
LOGO = "https://us.vesprowallpapers.com/assets/logo/apple-touch-icon.png"
MEMBROS = "https://members.vesprowallpapers.com/"
CK = {  # ids em ../it-kashpay/ids.md
    "essential": "https://checkout.kashpay.com/checkout/checkout-1798248774636",
    "complete": "https://checkout.kashpay.com/checkout/checkout-1798248795287",
    "offer": "https://checkout.kashpay.com/checkout/checkout-1798248816698",
    "movies": "https://checkout.kashpay.com/checkout/checkout-1798248936125",
    "msig": "https://checkout.kashpay.com/checkout/checkout-1798248955561",
    "moffer": "https://checkout.kashpay.com/checkout/checkout-1798248975850",
}
DESC_C = "150 sfondi dipinti a olio, in 4K, con le versioni ultrawide, iPad e schermata di blocco"
DESC_MS = "Più di 80 opere di cinema e i 150 sfondi della Signature Collection, con le versioni ultrawide, iPad e schermata di blocco"
PROD = {
    "essential": dict(nome="VESPRO™ Essential Collection", desc="75 sfondi dipinti a olio, in 4K per computer e smartphone",
                      preco="7,90 €", antes="", img=IMG["essential"], ck=CK["essential"], dias=7, qtd="75 sfondi"),
    "complete": dict(nome="VESPRO™ Complete Collection", desc=DESC_C,
                     preco="15,90 €", antes="", img=IMG["complete"], ck=CK["complete"], dias=30, qtd="150 sfondi e i bonus"),
    "offer": dict(nome="VESPRO™ Complete Collection", desc=DESC_C,
                  preco="11,90 €", antes="15,90 €", img=IMG["complete"], ck=CK["offer"], dias=30, qtd="150 sfondi e i bonus"),
    "movies": dict(nome="VESPRO™ Movies Collection", desc="Più di 80 opere di cinema dipinte a olio, in 4K per computer e smartphone",
                   preco="7,90 €", antes="", img=IMG["movies"], ck=CK["movies"], dias=7, qtd="opere di cinema"),
    "msig": dict(nome="VESPRO™ Movies + Signature Collection", desc=DESC_MS,
                 preco="15,90 €", antes="", img=IMG["movies-signature"], ck=CK["msig"], dias=30, qtd="opere di cinema e 150 sfondi"),
    "moffer": dict(nome="VESPRO™ Movies + Signature Collection", desc=DESC_MS,
                   preco="11,90 €", antes="15,90 €", img=IMG["movies-signature"], ck=CK["moffer"], dias=30, qtd="opere di cinema e 150 sfondi"),
}

F = "font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;"
SERIF = "font-family:Georgia,'Times New Roman',serif;"
DIV = '<tr><td style="padding:26px 32px 0;"><div style="border-top:1px solid #1d2530;font-size:0;line-height:0;">&nbsp;</div></td></tr>'


def secao(titulo):
    return f'<tr><td style="padding:22px 32px 4px;"><p style="margin:0;font-size:11px;letter-spacing:3px;text-transform:uppercase;color:#d9b878;font-weight:700;">{titulo}</p></td></tr>'


def linhas(itens):
    ps = "".join(f'<p style="margin:0 0 6px;font-size:13px;line-height:1.55;color:#d9d9d9;">{t}</p>' for t in itens)
    return f'<tr><td style="padding:8px 32px 0;">{ps}</td></tr>'


def botao(texto, url):
    return (f'<tr><td align="center" style="padding:22px 32px 0;"><a href="{url}" style="display:inline-block;padding:13px 26px;'
            f'border-radius:999px;background:#d9b878;color:#060a10;font-size:13px;font-weight:700;letter-spacing:1px;'
            f'text-transform:uppercase;text-decoration:none;">{texto}</a></td></tr>')


def confianca(texto):
    return f'<tr><td align="center" style="padding:14px 32px 0;"><p style="margin:0;font-size:12px;letter-spacing:1px;color:#d9b878;">{texto}</p></td></tr>'


def caixa(texto):
    return (f'<tr><td style="padding:26px 32px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" '
            f'style="border:1px solid #6b5c3e;border-radius:12px;"><tr><td style="padding:16px 20px;font-size:13px;line-height:1.55;'
            f'color:#d9d9d9;">{texto}</td></tr></table></td></tr>')


def produto(p, url):
    antes = f'<span style="color:#8a8f96;font-weight:400;text-decoration:line-through;">{p["antes"]}</span> ' if p["antes"] else ""
    return (f'<tr><td style="padding:22px 32px 0;"><a href="{url}"><img src="{p["img"]}" width="536" alt="{p["nome"]}" '
            f'style="display:block;width:100%;max-width:536px;height:auto;border:0;border-radius:10px;" /></a></td></tr>'
            f'<tr><td style="padding:14px 32px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>'
            f'<td valign="top"><p style="margin:0 0 4px;font-size:15px;line-height:1.35;color:#ffffff;font-weight:600;">{p["nome"]}</p>'
            f'<p style="margin:0;font-size:12px;line-height:1.5;color:#a6a6a6;">{p["desc"]}</p></td>'
            f'<td align="right" valign="top" style="padding-left:12px;white-space:nowrap;"><p style="margin:0;font-size:15px;color:#d9b878;font-weight:700;">{antes}{p["preco"]}</p></td>'
            f'</tr></table></td></tr>')


def email(topo, rotulo, h1, intro, corpo, pre):
    return f"""<div style="margin:0;padding:0;background:#e9e6e0;">
<div style="display:none;max-height:0;overflow:hidden;">{pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#e9e6e0;padding:16px 12px 40px;"><tr><td align="center">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#060a10;border-radius:16px;overflow:hidden;{F}">
<tr><td style="padding:18px 32px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td style="font-size:11px;letter-spacing:1px;color:#8a8f96;">{topo}</td><td align="right" style="font-size:11px;letter-spacing:1px;color:#8a8f96;">VESPRO™</td></tr></table></td></tr>
<tr><td align="center" style="padding:26px 32px 4px;"><img src="{LOGO}" width="56" height="56" alt="VESPRO" style="display:block;border:0;border-radius:12px;margin:0 auto;" /><div style="{SERIF}font-size:13px;letter-spacing:6px;color:#d9b878;padding-top:10px;">VESPRO</div></td></tr>
<tr><td align="center" style="padding:22px 40px 4px;"><p style="margin:0 0 10px;font-size:11px;letter-spacing:3px;text-transform:uppercase;color:#d9b878;font-weight:700;">{rotulo}</p><h1 style="margin:0;{SERIF}font-weight:400;font-size:32px;line-height:1.15;color:#ffffff;">{h1}</h1></td></tr>
<tr><td align="center" style="padding:14px 44px 6px;"><p style="margin:0;font-size:15px;line-height:1.6;color:#d9d9d9;">{intro}</p></td></tr>
{corpo}
<tr><td style="padding:28px 32px 0;"><div style="border-top:1px solid #1d2530;font-size:0;line-height:0;">&nbsp;</div></td></tr>
<tr><td align="center" style="padding:22px 32px 34px;"><div style="{SERIF}font-size:18px;letter-spacing:7px;color:#ffffff;padding-bottom:12px;">VESPRO</div>
<p style="margin:0 0 16px;font-size:12px;line-height:1.6;"><a href="{MEMBROS}" style="color:#d9d9d9;text-decoration:none;">Area membri</a> &nbsp;·&nbsp; <a href="https://www.instagram.com/vesprowallpapers.co/" style="color:#d9d9d9;text-decoration:none;">Instagram</a></p>
<p style="margin:0 0 6px;font-size:12px;line-height:1.6;color:#8a8f96;">Hai una domanda? Rispondi a questa email o scrivi a <a href="mailto:support@vesprowallpapers.com" style="color:#d9b878;">support@vesprowallpapers.com</a></p>
<p style="margin:0;font-size:11px;line-height:1.6;color:#5f646b;">© VESPRO™</p></td></tr>
</table></td></tr></table></div>"""


saida = {}

# 1. acesso (cada produto · IT)
saida["acesso"] = email(
    "Ordine confermato", "Ordine confermato", f"Ciao {{{{nomeCliente}}}}!",
    "Grazie per il tuo ordine. I tuoi sfondi VESPRO™ ti aspettano nella tua area membri, a piena risoluzione per computer e smartphone.",
    '<tr><td style="padding:18px 32px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#0d131c;border-radius:12px;"><tr>'
    '<td style="padding:16px 20px;"><p style="margin:0 0 4px;font-size:11px;letter-spacing:2px;text-transform:uppercase;color:#8a8f96;">Il tuo ordine</p>'
    '<p style="margin:0;font-size:15px;line-height:1.4;color:#ffffff;font-weight:600;">{{produto}}</p></td></tr></table></td></tr>'
    + botao("Apri la mia area membri", MEMBROS)
    + confianca("Accesso immediato · Piena risoluzione · Tuoi per sempre")
    + DIV + secao("Come entrare")
    + linhas(['<b style="color:#fff;">1.</b> Vai su <a href="' + MEMBROS + '" style="color:#d9b878;">members.vesprowallpapers.com</a>',
              f'<b style="color:#fff;">2.</b> Scrivi l’email che hai usato per l’acquisto: <b style="color:#fff;">{{{{emailCliente}}}}</b>',
              '<b style="color:#fff;">3.</b> Premi “Sign in”. Niente password e niente codice. L’area membri è in inglese.'])
    + DIV + secao("Pronto in 30 secondi")
    + linhas([f'<b style="color:#fff;">Mac:</b> Impostazioni di Sistema, Sfondo, Aggiungi foto, poi scegli il dipinto.',
              f'<b style="color:#fff;">Windows:</b> clic destro sul file, poi “Imposta come sfondo del desktop”.',
              f'<b style="color:#fff;">iPhone:</b> salva l’immagine in Foto, poi Condividi, “Usa come sfondo”.'])
    + caixa(f"Conserva questa email per tornare quando vuoi: tutto quello che hai comprato resta nella tua area membri. Ti serve una mano? Rispondi pure, ti aiuta una persona vera."),
    "I tuoi dipinti sono pronti. Apri l’area membri con l’email usata per l’acquisto.")

# 2 a 13. checkout abandonado
for chave in ["essential", "complete", "offer", "movies", "msig", "moffer"]:
    p = PROD[chave]
    preco_txt = f'<b style="color:#fff;">{p["preco"].replace(" ", NB)}</b>' + (f' (invece di {p["antes"].replace(" ", NB)})' if p["antes"] else "")
    conf = f"Accesso immediato · Pagamento unico · {p['dias']} giorni soddisfatti o rimborsati"
    ajuda = caixa("Qualche problema con il pagamento? Rispondi a questa email e una persona vera ti aiuta a completare l’ordine.")
    saida[f"abandono1-{chave}"] = email(
        "Il tuo ordine", "Il tuo ordine", 'I tuoi sfondi <em style="color:#d9b878;">ti aspettano</em>',
        f"Ciao {{{{nomeCliente}}}}, il tuo ordine è ancora aperto, a {preco_txt}. Con un clic torni al pagamento, e per finire basta meno di un minuto.",
        produto(p, p["ck"]) + botao("Completa l’ordine", p["ck"]) + confianca(conf) + ajuda,
        "I tuoi dipinti sono ancora qui. Riprendi da dove avevi lasciato.")
    saida[f"abandono2-{chave}"] = email(
        "Il tuo ordine", "Il tuo ordine", f'Ci stai <em style="color:#d9b878;">ancora pensando?</em>',
        f"Ciao {{{{nomeCliente}}}}, due righe nel caso ieri fosse una giornata piena. Ogni sfondo ha l’aspetto di un dipinto a olio, con pennellate dense e materiche, e il tuo ordine è ancora aperto a {preco_txt}.",
        produto(p, p["ck"]) + botao("Prendo i miei sfondi", p["ck"]) + confianca(conf) + ajuda,
        "Pennellate dense e materiche. Il tuo ordine è ancora aperto.")

# 14 a 19. pagamento recusado
for chave in ["essential", "complete", "offer", "movies", "msig", "moffer"]:
    p = PROD[chave]
    saida[f"recusado-{chave}"] = email(
        "Pagamento non riuscito", "Pagamento non riuscito", 'Il pagamento <em style="color:#d9b878;">non è andato a buon fine</em>',
        f"Ciao {{{{nomeCliente}}}}, il pagamento non è stato accettato, quindi non ti è stato addebitato nulla. Succede spesso: a volte la banca blocca il primo acquisto online su un nuovo negozio, oppure c’è un piccolo errore nei dati della carta.",
        produto(p, p["ck"])
        + DIV + secao("Come risolvere in fretta")
        + linhas(['<b style="color:#fff;">1.</b> Riprova controllando il numero della carta, la scadenza e il CVC.',
                  '<b style="color:#fff;">2.</b> Paga con Apple Pay o Google Pay, se il tuo telefono te lo propone. Di solito passa al primo colpo.',
                  '<b style="color:#fff;">3.</b> Usa un’altra carta (se è prepagata, come la Postepay, controlla che ci sia abbastanza credito) o chiedi alla tua banca di autorizzare l’acquisto.'])
        + botao("Riprova", p["ck"])
        + confianca(f"Appena il pagamento passa sono tuoi: {p['qtd']}")
        + caixa(f"Non va ancora? Rispondi a questa email e una persona vera ti aiuta."),
        "Non ti è stato addebitato nulla. Ecco come completare l’ordine in un minuto.")

for k, v in saida.items():
    io.open(os.path.join(AQUI, k + ".html"), "w", encoding="utf-8").write(v)
    print(k, len(v))
