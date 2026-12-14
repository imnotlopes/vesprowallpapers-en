"""Gera os e-mails da KashPay da ALEMANHA (euro, alemão com "du") a partir do modelo do Reino Unido (gerar_emails_uk.py).
Saída em de/. Acesso (funil "VESPRO DE: acesso", um passo por produto DE), abandono e recusa."""
import io, os

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "de")
os.makedirs(AQUI, exist_ok=True)
IMG = {
    "essential": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1795807453681-koa7giwchc.jpg",
    "complete": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1795808056971-kb3d5gbd48a.jpg",
    "movies": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1796423314166-xhw7r6us3k.jpg",
    "movies-signature": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1796423321611-lrade8ao2on.jpg",
}
# trocar para de.vesprowallpapers.com quando o DNS do subdomínio estiver no ar (mesmo arquivo)
# o e-mail de acesso segue com o logo do us (é o que está na KashPay); abandono e recusa usam o do de (11/12/2026)
LOGO = "https://us.vesprowallpapers.com/assets/logo/apple-touch-icon.png"
LOGO_DE = "https://de.vesprowallpapers.com/assets/logo/apple-touch-icon.png"
MEMBROS = "https://members.vesprowallpapers.com/"
CK = {
    "essential": "https://checkout.kashpay.com.br/checkout/checkout-1797006469439",
    "complete": "https://checkout.kashpay.com.br/checkout/checkout-1797006497168",
    "offer": "https://checkout.kashpay.com.br/checkout/checkout-1797006511662",
    # landing de /movies (ids em ../de-kashpay/ids.md)
    "movies": "https://checkout.kashpay.com.br/checkout/checkout-1797006525704",
    "msig": "https://checkout.kashpay.com.br/checkout/checkout-1797006540523",
    "moffer": "https://checkout.kashpay.com.br/checkout/checkout-1797006555684",
}
PROD = {
    "essential": dict(nome="VESPRO™ Essential Collection", desc="75 Impasto Öl Wallpapers in 4K für Laptop und Handy",
                      preco="7,90 €", antes="", img=IMG["essential"], ck=CK["essential"], dias=7, qtd="75 Wallpapers"),
    "complete": dict(nome="VESPRO™ Complete Collection", desc="150 Impasto Öl Wallpapers in 4K, dazu Versionen für Ultrawide, iPad und Sperrbildschirm",
                     preco="15,90 €", antes="", img=IMG["complete"], ck=CK["complete"], dias=30, qtd="150 Wallpapers und Boni"),
    "offer": dict(nome="VESPRO™ Complete Collection", desc="150 Impasto Öl Wallpapers in 4K, dazu Versionen für Ultrawide, iPad und Sperrbildschirm",
                  preco="11,90 €", antes="15,90 €", img=IMG["complete"], ck=CK["offer"], dias=30, qtd="150 Wallpapers und Boni"),
    "movies": dict(nome="VESPRO™ Movies Collection", desc="Über 80 Filmkunstwerke in Impasto Öl gemalt, in 4K für Laptop und Handy",
                   preco="7,90 €", antes="", img=IMG["movies"], ck=CK["movies"], dias=7, qtd="über 80 Filmkunstwerke"),
    "msig": dict(nome="VESPRO™ Movies + Signature Collection", desc="Über 80 Filmkunstwerke plus die 150 Wallpapers der Signature Collection, mit Versionen für Ultrawide, iPad und Sperrbildschirm",
                 preco="15,90 €", antes="", img=IMG["movies-signature"], ck=CK["msig"], dias=30, qtd="Filmkunstwerke und 150 Wallpapers"),
    "moffer": dict(nome="VESPRO™ Movies + Signature Collection", desc="Über 80 Filmkunstwerke plus die 150 Wallpapers der Signature Collection, mit Versionen für Ultrawide, iPad und Sperrbildschirm",
                   preco="11,90 €", antes="15,90 €", img=IMG["movies-signature"], ck=CK["moffer"], dias=30, qtd="Filmkunstwerke und 150 Wallpapers"),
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
<p style="margin:0 0 16px;font-size:12px;line-height:1.6;"><a href="{MEMBROS}" style="color:#d9d9d9;text-decoration:none;">Mitgliederbereich</a> &nbsp;·&nbsp; <a href="https://www.instagram.com/vesprowallpapers.co/" style="color:#d9d9d9;text-decoration:none;">Instagram</a></p>
<p style="margin:0 0 6px;font-size:12px;line-height:1.6;color:#8a8f96;">Fragen? Antworte auf diese E-Mail oder schreib an <a href="mailto:support@vesprowallpapers.com" style="color:#d9b878;">support@vesprowallpapers.com</a></p>
<p style="margin:0;font-size:11px;line-height:1.6;color:#5f646b;">© VESPRO™</p></td></tr>
</table></td></tr></table></div>"""


saida = {}

# 1. acesso (cada produto · DE; o funil de acesso em inglês não inclui os produtos DE)
saida["acesso"] = email(
    "Bestellung bestätigt", "Bestellung bestätigt", "Hallo, {{nomeCliente}}!",
    "Danke für deine Bestellung. Deine VESPRO™ Wallpapers sind in deinem Mitgliederbereich bereit, in voller Auflösung für Laptop und Handy.",
    '<tr><td style="padding:18px 32px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#0d131c;border-radius:12px;"><tr>'
    '<td style="padding:16px 20px;"><p style="margin:0 0 4px;font-size:11px;letter-spacing:2px;text-transform:uppercase;color:#8a8f96;">Deine Bestellung</p>'
    '<p style="margin:0;font-size:15px;line-height:1.4;color:#ffffff;font-weight:600;">{{produto}}</p></td></tr></table></td></tr>'
    + botao("Mitgliederbereich öffnen", MEMBROS)
    + confianca("Sofortiger Zugang · Volle Auflösung · Gehört für immer dir")
    + DIV + secao("So kommst du rein")
    + linhas(['<b style="color:#fff;">1.</b> Geh auf <a href="' + MEMBROS + '" style="color:#d9b878;">members.vesprowallpapers.com</a>',
              '<b style="color:#fff;">2.</b> Gib die E-Mail ein, mit der du gekauft hast: <b style="color:#fff;">{{emailCliente}}</b>',
              '<b style="color:#fff;">3.</b> Tippe auf "Sign in". Kein Passwort, kein Code. Der Mitgliederbereich ist auf Englisch.'])
    + DIV + secao("In 30 Sekunden eingerichtet")
    + linhas(['<b style="color:#fff;">Mac:</b> Systemeinstellungen, Hintergrundbild, Foto hinzufügen, dann das Gemälde auswählen.',
              '<b style="color:#fff;">Windows:</b> Rechtsklick auf die Datei und "Als Desktophintergrund festlegen" wählen.',
              '<b style="color:#fff;">iPhone:</b> Bild in Fotos sichern, dann Teilen, "Als Hintergrundbild verwenden".'])
    + caixa("Bewahre diese E-Mail auf, damit du jederzeit zurückkommen kannst: Alles, was du gekauft hast, bleibt in deinem Mitgliederbereich. Brauchst du etwas? Antworte einfach, und ein echter Mensch hilft dir."),
    "Deine Gemälde sind bereit. Öffne deinen Mitgliederbereich mit der E-Mail, mit der du gekauft hast.")

LOGO = LOGO_DE

# 2 a 7. checkout abandonado
for chave, rot in [("essential", "Essential"), ("complete", "Complete"), ("offer", "Special Offer"), ("movies", "Movies"), ("msig", "Movies + Signature"), ("moffer", "Movies Special Offer")]:
    p = PROD[chave]
    preco_txt = f'<b style="color:#fff;">{p["preco"]}</b>' + (f' (statt {p["antes"]})' if p["antes"] else "")
    conf = f"Sofortiger Zugang · Einmalzahlung · {p['dias']} Tage Geld-zurück-Garantie"
    ajuda = caixa("Beim Checkout ist etwas schiefgelaufen? Antworte auf diese E-Mail, und ein echter Mensch hilft dir, deine Bestellung abzuschließen.")
    saida[f"abandono1-{chave}"] = email(
        "Deine Bestellung", "Deine Bestellung", 'Deine Wallpapers <em style="color:#d9b878;">warten noch</em>',
        f"Hallo {{{{nomeCliente}}}}, deine Bestellung ist noch offen, für {preco_txt}. Ein Klick bringt dich zurück zum Checkout, und der Abschluss dauert keine Minute.",
        produto(p, p["ck"]) + botao("Bestellung abschließen", p["ck"]) + confianca(conf) + ajuda,
        "Deine Gemälde sind gespeichert. Mach genau da weiter, wo du aufgehört hast.")
    saida[f"abandono2-{chave}"] = email(
        "Deine Bestellung", "Deine Bestellung", 'Noch am <em style="color:#d9b878;">Überlegen?</em>',
        f"Hallo {{{{nomeCliente}}}}, nur eine kurze Nachricht, falls gestern viel los war. Jedes Gemälde ist in dickem Impasto Öl gemalt, mit echter Textur und echten Pinselstrichen, und es ist weiterhin für {preco_txt} erhältlich.",
        produto(p, p["ck"]) + botao("Meine Wallpapers holen", p["ck"]) + confianca(conf) + ajuda,
        "Echte Textur, echte Pinselstriche. Deine Bestellung ist noch offen.")

# 8 a 10. pagamento recusado
for chave in ["essential", "complete", "offer", "movies", "msig", "moffer"]:
    p = PROD[chave]
    saida[f"recusado-{chave}"] = email(
        "Zahlung nicht genehmigt", "Zahlung nicht genehmigt", 'Deine Zahlung ist <em style="color:#d9b878;">nicht durchgegangen</em>',
        "Hallo {{nomeCliente}}, deine Zahlung wurde nicht genehmigt, es wurde also nichts abgebucht. Das passiert oft: Banken blockieren manchmal den ersten Onlinekauf bei einem neuen Shop, oder bei den Kartendaten hat sich ein Tippfehler eingeschlichen.",
        produto(p, p["ck"])
        + DIV + secao("So klappt es schnell")
        + linhas(['<b style="color:#fff;">1.</b> Versuch es noch einmal und prüfe Kartennummer, Ablaufdatum und CVC.',
                  '<b style="color:#fff;">2.</b> Zahl mit Apple Pay oder Google Pay, wenn dein Handy das anbietet. Das klappt meist beim ersten Versuch.',
                  '<b style="color:#fff;">3.</b> Nutze eine andere Karte oder bitte deine Bank, den Kauf freizugeben.'])
        + botao("Erneut versuchen", p["ck"])
        + confianca(f"Deine {p['qtd']} sind bereit, sobald die Zahlung durchgeht")
        + caixa("Kommst du nicht weiter? Antworte auf diese E-Mail, und ein echter Mensch hilft dir."),
        "Es wurde nichts abgebucht. So schließt du deine Bestellung in einer Minute ab.")

for k, v in saida.items():
    io.open(os.path.join(AQUI, k + ".html"), "w", encoding="utf-8").write(v)
    print(k, len(v))
