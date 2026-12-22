"""Gera os e-mails da KashPay da FRANÇA (euro, francês com "vous") a partir do modelo da Alemanha (gerar_emails_de.py).
Saída em fr/. Acesso (funil "VESPRO FR: acesso", um passo por produto FR), abandono e recusa."""
import io, os

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fr")
os.makedirs(AQUI, exist_ok=True)
NB = "\u00a0"  # espaço inseparável antes de ? ! : ;
IMG = {
    "essential": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1795807453681-koa7giwchc.jpg",
    "complete": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1795808056971-kb3d5gbd48a.jpg",
    "movies": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1796423314166-xhw7r6us3k.jpg",
    "movies-signature": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1796423321611-lrade8ao2on.jpg",
}
# fr.vesprowallpapers.com ainda sem DNS: logo do us (trocar quando o fr estiver no ar)
LOGO = "https://us.vesprowallpapers.com/assets/logo/apple-touch-icon.png"
MEMBROS = "https://members.vesprowallpapers.com/"
CK = {  # ids em ../fr-kashpay/ids.md
    "essential": "https://checkout.kashpay.com/checkout/checkout-1797830945131",
    "complete": "https://checkout.kashpay.com/checkout/checkout-1797831123589",
    "offer": "https://checkout.kashpay.com/checkout/checkout-1797831141434",
    "movies": "https://checkout.kashpay.com/checkout/checkout-1797831274119",
    "msig": "https://checkout.kashpay.com/checkout/checkout-1797831294009",
    "moffer": "https://checkout.kashpay.com/checkout/checkout-1797831320972",
}
DESC_C = "150 fonds d’écran peints à l’huile en impasto, en 4K, avec les versions ultrawide, iPad et écran de verrouillage"
DESC_MS = "Plus de 80 œuvres de cinéma et les 150 fonds d’écran de la Signature Collection, avec les versions ultrawide, iPad et écran de verrouillage"
PROD = {
    "essential": dict(nome="VESPRO™ Essential Collection", desc="75 fonds d’écran peints à l’huile en impasto, en 4K pour ordinateur et smartphone",
                      preco="7,90 €", antes="", img=IMG["essential"], ck=CK["essential"], dias=7, qtd="75 fonds d’écran"),
    "complete": dict(nome="VESPRO™ Complete Collection", desc=DESC_C,
                     preco="15,90 €", antes="", img=IMG["complete"], ck=CK["complete"], dias=30, qtd="150 fonds d’écran et vos bonus"),
    "offer": dict(nome="VESPRO™ Complete Collection", desc=DESC_C,
                  preco="11,90 €", antes="15,90 €", img=IMG["complete"], ck=CK["offer"], dias=30, qtd="150 fonds d’écran et vos bonus"),
    "movies": dict(nome="VESPRO™ Movies Collection", desc="Plus de 80 œuvres de cinéma peintes à l’huile en impasto, en 4K pour ordinateur et smartphone",
                   preco="7,90 €", antes="", img=IMG["movies"], ck=CK["movies"], dias=7, qtd="œuvres de cinéma"),
    "msig": dict(nome="VESPRO™ Movies + Signature Collection", desc=DESC_MS,
                 preco="15,90 €", antes="", img=IMG["movies-signature"], ck=CK["msig"], dias=30, qtd="œuvres de cinéma et 150 fonds d’écran"),
    "moffer": dict(nome="VESPRO™ Movies + Signature Collection", desc=DESC_MS,
                   preco="11,90 €", antes="15,90 €", img=IMG["movies-signature"], ck=CK["moffer"], dias=30, qtd="œuvres de cinéma et 150 fonds d’écran"),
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
<p style="margin:0 0 16px;font-size:12px;line-height:1.6;"><a href="{MEMBROS}" style="color:#d9d9d9;text-decoration:none;">Espace membres</a> &nbsp;·&nbsp; <a href="https://www.instagram.com/vesprowallpapers.co/" style="color:#d9d9d9;text-decoration:none;">Instagram</a></p>
<p style="margin:0 0 6px;font-size:12px;line-height:1.6;color:#8a8f96;">Une question{NB}? Répondez à cet e-mail ou écrivez à <a href="mailto:support@vesprowallpapers.com" style="color:#d9b878;">support@vesprowallpapers.com</a></p>
<p style="margin:0;font-size:11px;line-height:1.6;color:#5f646b;">© VESPRO™</p></td></tr>
</table></td></tr></table></div>"""


saida = {}

# 1. acesso (cada produto · FR)
saida["acesso"] = email(
    "Commande confirmée", "Commande confirmée", f"Bonjour {{{{nomeCliente}}}}{NB}!",
    "Merci pour votre commande. Vos fonds d’écran VESPRO™ vous attendent dans votre espace membres, en pleine résolution pour ordinateur et smartphone.",
    '<tr><td style="padding:18px 32px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#0d131c;border-radius:12px;"><tr>'
    '<td style="padding:16px 20px;"><p style="margin:0 0 4px;font-size:11px;letter-spacing:2px;text-transform:uppercase;color:#8a8f96;">Votre commande</p>'
    '<p style="margin:0;font-size:15px;line-height:1.4;color:#ffffff;font-weight:600;">{{produto}}</p></td></tr></table></td></tr>'
    + botao("Ouvrir mon espace membres", MEMBROS)
    + confianca("Accès immédiat · Pleine résolution · À vous pour toujours")
    + DIV + secao("Pour y accéder")
    + linhas(['<b style="color:#fff;">1.</b> Allez sur <a href="' + MEMBROS + '" style="color:#d9b878;">members.vesprowallpapers.com</a>',
              f'<b style="color:#fff;">2.</b> Saisissez l’e-mail utilisé pour l’achat{NB}: <b style="color:#fff;">{{{{emailCliente}}}}</b>',
              '<b style="color:#fff;">3.</b> Appuyez sur « Sign in ». Pas de mot de passe, pas de code. L’espace membres est en anglais.'])
    + DIV + secao("Installé en 30 secondes")
    + linhas([f'<b style="color:#fff;">Mac{NB}:</b> Réglages Système, Fond d’écran, Ajouter une photo, puis choisissez la peinture.',
              f'<b style="color:#fff;">Windows{NB}:</b> clic droit sur le fichier, puis « Choisir comme arrière-plan du Bureau ».',
              f'<b style="color:#fff;">iPhone{NB}:</b> enregistrez l’image dans Photos, puis Partager, « Utiliser en fond d’écran ».'])
    + caixa(f"Gardez cet e-mail pour revenir quand vous voulez{NB}: tout ce que vous avez acheté reste dans votre espace membres. Besoin d’aide{NB}? Répondez simplement, une vraie personne vous aidera."),
    "Vos peintures sont prêtes. Ouvrez votre espace membres avec l’e-mail utilisé pour l’achat.")

# 2 a 13. checkout abandonado
for chave in ["essential", "complete", "offer", "movies", "msig", "moffer"]:
    p = PROD[chave]
    preco_txt = f'<b style="color:#fff;">{p["preco"].replace(" ", NB)}</b>' + (f' (au lieu de {p["antes"].replace(" ", NB)})' if p["antes"] else "")
    conf = f"Accès immédiat · Paiement unique · Garantie {p['dias']} jours satisfait ou remboursé"
    ajuda = caixa("Un souci pendant le paiement{NB}? Répondez à cet e-mail et une vraie personne vous aidera à finaliser votre commande.".replace("{NB}", NB))
    saida[f"abandono1-{chave}"] = email(
        "Votre commande", "Votre commande", 'Vos fonds d’écran <em style="color:#d9b878;">vous attendent</em>',
        f"Bonjour {{{{nomeCliente}}}}, votre commande est toujours ouverte, pour {preco_txt}. Un clic vous ramène au paiement, et il faut moins d’une minute pour finaliser.",
        produto(p, p["ck"]) + botao("Finaliser ma commande", p["ck"]) + confianca(conf) + ajuda,
        "Vos peintures sont gardées de côté. Reprenez là où vous en étiez.")
    saida[f"abandono2-{chave}"] = email(
        "Votre commande", "Votre commande", f'Vous <em style="color:#d9b878;">hésitez encore{NB}?</em>',
        f"Bonjour {{{{nomeCliente}}}}, juste un petit mot au cas où hier a été chargé. Chaque peinture est réalisée à l’huile en impasto épais, avec une vraie texture et de vrais coups de pinceau, et elle est toujours disponible pour {preco_txt}.",
        produto(p, p["ck"]) + botao("Récupérer mes fonds d’écran", p["ck"]) + confianca(conf) + ajuda,
        "Vraie texture, vrais coups de pinceau. Votre commande est toujours ouverte.")

# 14 a 19. pagamento recusado
for chave in ["essential", "complete", "offer", "movies", "msig", "moffer"]:
    p = PROD[chave]
    saida[f"recusado-{chave}"] = email(
        "Paiement refusé", "Paiement refusé", 'Votre paiement <em style="color:#d9b878;">n’est pas passé</em>',
        f"Bonjour {{{{nomeCliente}}}}, votre paiement n’a pas été accepté, donc rien n’a été débité. Ça arrive souvent{NB}: les banques bloquent parfois le premier achat en ligne sur une nouvelle boutique, ou une petite faute de frappe s’est glissée dans les données de la carte.",
        produto(p, p["ck"])
        + DIV + secao("Pour que ça passe vite")
        + linhas(['<b style="color:#fff;">1.</b> Réessayez en vérifiant le numéro de carte, la date d’expiration et le CVC.',
                  '<b style="color:#fff;">2.</b> Payez avec Apple Pay ou Google Pay si votre téléphone le propose. Ça passe en général du premier coup.',
                  '<b style="color:#fff;">3.</b> Utilisez une autre carte ou demandez à votre banque d’autoriser l’achat.'])
        + botao("Réessayer", p["ck"])
        + confianca(f"Vos {p['qtd']} vous attendent dès que le paiement passe")
        + caixa(f"Ça ne passe toujours pas{NB}? Répondez à cet e-mail et une vraie personne vous aidera."),
        "Rien n’a été débité. Voici comment finaliser votre commande en une minute.")

for k, v in saida.items():
    io.open(os.path.join(AQUI, k + ".html"), "w", encoding="utf-8").write(v)
    print(k, len(v))
