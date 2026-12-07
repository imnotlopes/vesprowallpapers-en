"""Gera os e-mails da KashPay do REINO UNIDO (libras, inglês britânico) a partir do modelo dos EUA (gerar_emails.py).
Saída em uk/. Só abandono e recusa: o e-mail de acesso é o mesmo para todos os produtos."""
import io, os

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uk")
os.makedirs(AQUI, exist_ok=True)
IMG = {
    "essential": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1795807453681-koa7giwchc.jpg",
    "complete": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1795808056971-kb3d5gbd48a.jpg",
    "movies": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1796423314166-xhw7r6us3k.jpg",
    "movies-signature": "https://jzrwfrdwgjuarybyegao.supabase.co/storage/v1/object/public/email-images/1796423321611-lrade8ao2on.jpg",
}
# trocar para uk.vesprowallpapers.com quando o DNS do subdomínio estiver no ar (mesmo arquivo)
LOGO = "https://us.vesprowallpapers.com/assets/logo/apple-touch-icon.png"
MEMBROS = "https://members.vesprowallpapers.com/"
CK = {
    "essential": "https://checkout.kashpay.com/checkout/checkout-1796621425064",
    "complete": "https://checkout.kashpay.com/checkout/checkout-1796621527624",
    "offer": "https://checkout.kashpay.com/checkout/checkout-1796621611722",
    # landing uk /movies (ids em ../uk-kashpay/ids.md)
    "movies": "https://checkout.kashpay.com/checkout/checkout-1796621764075",
    "msig": "https://checkout.kashpay.com/checkout/checkout-1796622009539",
    "moffer": "https://checkout.kashpay.com/checkout/checkout-1796622032835",
}
PROD = {
    "essential": dict(nome="VESPRO™ Essential Collection", desc="75 impasto oil wallpapers in 4K for laptop and phone",
                      preco="£9.90", antes="", img=IMG["essential"], ck=CK["essential"], dias=7, qtd="75 wallpapers"),
    "complete": dict(nome="VESPRO™ Complete Collection", desc="150 impasto oil wallpapers in 4K, plus ultrawide, iPad and lock screen versions",
                     preco="£19.90", antes="", img=IMG["complete"], ck=CK["complete"], dias=30, qtd="150 wallpapers and bonuses"),
    "offer": dict(nome="VESPRO™ Complete Collection", desc="150 impasto oil wallpapers in 4K, plus ultrawide, iPad and lock screen versions",
                  preco="£14.90", antes="£19.90", img=IMG["complete"], ck=CK["offer"], dias=30, qtd="150 wallpapers and bonuses"),
    "movies": dict(nome="VESPRO™ Movies Collection", desc="80+ film artworks painted in impasto oil, in 4K for laptop and phone",
                   preco="£9.90", antes="", img=IMG["movies"], ck=CK["movies"], dias=7, qtd="80+ film artworks"),
    "msig": dict(nome="VESPRO™ Movies + Signature Collection", desc="80+ film artworks plus the 150 wallpapers of the Signature Collection, with ultrawide, iPad and lock screen versions",
                 preco="£19.90", antes="", img=IMG["movies-signature"], ck=CK["msig"], dias=30, qtd="film artworks and 150 wallpapers"),
    "moffer": dict(nome="VESPRO™ Movies + Signature Collection", desc="80+ film artworks plus the 150 wallpapers of the Signature Collection, with ultrawide, iPad and lock screen versions",
                   preco="£14.90", antes="£19.90", img=IMG["movies-signature"], ck=CK["moffer"], dias=30, qtd="film artworks and 150 wallpapers"),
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
<p style="margin:0 0 16px;font-size:12px;line-height:1.6;"><a href="{MEMBROS}" style="color:#d9d9d9;text-decoration:none;">Members area</a> &nbsp;·&nbsp; <a href="https://www.instagram.com/vesprowallpapers.co/" style="color:#d9d9d9;text-decoration:none;">Instagram</a></p>
<p style="margin:0 0 6px;font-size:12px;line-height:1.6;color:#8a8f96;">Questions? Reply to this email or write to <a href="mailto:support@vesprowallpapers.com" style="color:#d9b878;">support@vesprowallpapers.com</a></p>
<p style="margin:0;font-size:11px;line-height:1.6;color:#5f646b;">© VESPRO™</p></td></tr>
</table></td></tr></table></div>"""


saida = {}

# 2 a 7. checkout abandonado
for chave, rot in [("essential", "Essential"), ("complete", "Complete"), ("offer", "Special Offer"), ("movies", "Movies"), ("msig", "Movies + Signature"), ("moffer", "Movies Special Offer")]:
    p = PROD[chave]
    preco_txt = f'<b style="color:#fff;">{p["preco"]}</b>' + (f' instead of {p["antes"]}' if p["antes"] else "")
    conf = f"Instant access · One-time payment · {p['dias']}-day money-back guarantee"
    ajuda = caixa("Something went wrong at checkout? Reply to this email and a real person will help you finish your order.")
    saida[f"abandono1-{chave}"] = email(
        "Your order", "Your order", 'Your wallpapers are <em style="color:#d9b878;">still waiting</em>',
        f"Hi {{{{nomeCliente}}}}, your order is still open for {preco_txt}. One click takes you back to checkout, and finishing takes less than a minute.",
        produto(p, p["ck"]) + botao("Finish my order", p["ck"]) + confianca(conf) + ajuda,
        "Your paintings are saved. Pick up right where you left off.")
    saida[f"abandono2-{chave}"] = email(
        "Your order", "Your order", 'Still <em style="color:#d9b878;">thinking it over?</em>',
        f"Hi {{{{nomeCliente}}}}, just a quick note in case yesterday got busy. Every painting is made in thick impasto oil, with real texture and brushstrokes, and it is still available for {preco_txt}.",
        produto(p, p["ck"]) + botao("Get my wallpapers", p["ck"]) + confianca(conf) + ajuda,
        "Real texture, real brushstrokes. Your order is still open.")

# 8 a 10. pagamento recusado
for chave in ["essential", "complete", "offer", "movies", "msig", "moffer"]:
    p = PROD[chave]
    saida[f"recusado-{chave}"] = email(
        "Payment not approved", "Payment not approved", 'Your payment <em style="color:#d9b878;">didn\'t go through</em>',
        "Hi {{nomeCliente}}, your payment was not approved, so nothing was charged. This is common: banks sometimes block a first online purchase from a new shop, or a card detail gets mistyped.",
        produto(p, p["ck"])
        + DIV + secao("A few quick ways to fix it")
        + linhas(['<b style="color:#fff;">1.</b> Try again and check the card number, expiry date and CVC.',
                  '<b style="color:#fff;">2.</b> Pay with Apple Pay or Google Pay if your phone offers it. It usually goes through on the first try.',
                  '<b style="color:#fff;">3.</b> Use another card, or ask your bank to allow the purchase.'])
        + botao("Try again", p["ck"])
        + confianca(f"Your {p['qtd']} are ready the moment the payment goes through")
        + caixa("Still stuck? Reply to this email and a real person will help you finish your order."),
        "Nothing was charged. Here is how to finish your order in a minute.")

for k, v in saida.items():
    io.open(os.path.join(AQUI, k + ".html"), "w", encoding="utf-8").write(v)
    print(k, len(v))
