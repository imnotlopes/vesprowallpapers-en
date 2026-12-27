"""Marca nova da VESPRO (palavra "vespro" pintada, sem o cavalo) nas imagens desta landing.

  - logo/, favicon.ico, acervo/*-400 e a foto cliente-notebook-56: copiados da landing do Brasil, que já tem a marca nova
  - acervo/capa-en-720 e collections-cover-720: capas do upsell e do downsell
  - checkout/*.jpg: capas do checkout próprio antigo (api/_ofertas.js)
  - og/vespro-en-1200x630.jpg: imagem de quando alguém compartilha o link
  - _build/emails-kashpay/imagens/: as 4 capas dos e-mails, para trocar dentro da KashPay
  - _build/it-hotmart/VESPRO-Accesso.pdf: PDF de acesso da Itália, para trocar dentro da Hotmart

Uso: python _build/gerar_marca.py ["pasta da landing Impasto"] ["pasta que tem a oil wallpaper"]
Depois de gerar, trocar o ?v= das imagens nas páginas.
"""
import os, shutil, subprocess, sys, tempfile
import cv2
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
BR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(RAIZ), "landing Impasto")
OIL = os.path.join(sys.argv[2] if len(sys.argv) > 2 else BR, "oil wallpaper")
LOJOU = os.path.join(OIL, "capas", "_gerador-lojou", "saida")
# capas dos e-mails que estão hoje na KashPay (só no computador, fora do git)
EMAILS = os.path.join(os.path.dirname(os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else BR)), "landing Impasto inglês", "assets", "email")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
sys.path.insert(0, os.path.join(OIL, "_marca-dagua"))
from marca_nova import marca

LOGO = Image.open(os.path.join(OIL, "logos-novas", "escolhida", "vespro-transparente.png")).convert("RGBA")
LOGO = LOGO.crop(LOGO.getchannel("A").point(lambda v: 255 * (v > 8)).getbbox())
asset = lambda *p: os.path.join(RAIZ, "assets", *p)


def copiar_do_brasil():
    for rel in ["favicon.ico", "assets/comunidade/cliente-notebook-56.webp"] \
            + ["assets/logo/" + n for n in ("vespro-nova.webp", "favicon-32.png", "apple-touch-icon.png", "icon-512.png")] \
            + ["assets/acervo/%s-400.webp" % n for n in ("polo-nuvem", "relogio-9-5", "no-risk-no-story")]:
        shutil.copyfile(os.path.join(BR, rel), os.path.join(RAIZ, rel))


def capa(origem, saida, caixa, meio_y, largura, lado=None):
    """Cobre o cavalo com a tinta vizinha da própria capa e põe a logo nova no lugar."""
    im = np.asarray(Image.open(origem).convert("RGB"))[:, :, ::-1].copy()
    x0, y0, x1, y1 = caixa; w, h = x1 - x0, y1 - y0
    im = cv2.seamlessClone(im[y0:y1, x0 - w - 10:x0 - 10], im, np.full((h, w), 255, np.uint8), (x0 + w // 2, y0 + h // 2), cv2.NORMAL_CLONE)
    im = Image.fromarray(im[:, :, ::-1])
    m = LOGO.resize((largura, round(largura * LOGO.height / LOGO.width)), Image.LANCZOS)
    im.paste(m, ((im.width - m.width) // 2, meio_y - m.height // 2), m)
    if lado: im = im.resize((lado, lado), Image.LANCZOS)
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    im.save(saida, quality=86 if saida.endswith("webp") else 90, **({"method": 6} if saida.endswith("webp") else {"optimize": True}))


QUADRADA = dict(caixa=(450, 34, 630, 186), meio_y=112, largura=250)   # capas de 1080 x 1080
EMAIL = dict(caixa=(425, 18, 575, 150), meio_y=88, largura=215)       # capas de 1000 x 611


def compartilhar():
    """Alinha a arte original com a imagem que já está no ar (mesmo recorte) e põe a marca d'água nova."""
    saida = asset("og", "vespro-en-1200x630.jpg")
    velha = Image.open(saida).convert("RGB")
    im = Image.open(os.path.join(OIL, "desktop", "049-snowboarder-montanha-pb.png")).convert("RGB")
    a, b = (cv2.cvtColor(np.asarray(i), cv2.COLOR_RGB2GRAY) for i in (im, velha))
    s = cv2.SIFT_create(6000); (ka, da), (kb, db) = s.detectAndCompute(a, None), s.detectAndCompute(b, None)
    bons = [m for m, n in cv2.BFMatcher().knnMatch(db, da, k=2) if m.distance < .7 * n.distance]
    M, ok = cv2.estimateAffinePartial2D(np.float32([ka[m.trainIdx].pt for m in bons]), np.float32([kb[m.queryIdx].pt for m in bons]))
    print("compartilhar: %d pontos em comum de %d, escala %.3f" % (ok.sum(), len(bons), np.hypot(*M[0, :2])))
    marca(Image.fromarray(cv2.warpAffine(np.asarray(im), M, velha.size, flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE))).save(saida, quality=88, optimize=True)


def pdf_italia():
    url = lambda p: "file:///" + os.path.abspath(p).replace("\\", "/")
    html = open(os.path.join(AQUI, "it-hotmart", "accesso.html"), encoding="utf-8").read()
    assert "../../assets/logo/vespro-nova.webp" in html
    html = html.replace("../../../landing Impasto/oil wallpaper", url(OIL)).replace("../../assets/", url(asset()) + "/")
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "accesso.html"); open(f, "w", encoding="utf-8").write(html)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files", "--user-data-dir=" + os.path.join(d, "p"),
                        "--virtual-time-budget=4000", "--print-to-pdf=" + os.path.join(AQUI, "it-hotmart", "VESPRO-Accesso.pdf"), url(f)],
                       check=True, capture_output=True, timeout=90)


if __name__ == "__main__":
    copiar_do_brasil()
    capa(os.path.join(LOJOU, "archive-1080.jpg"), asset("acervo", "capa-en-720.webp"), lado=720, **QUADRADA)
    capa(os.path.join(LOJOU, "collections-us-1080.jpg"), asset("acervo", "collections-cover-720.webp"), lado=720, **QUADRADA)
    for n in ("archive", "complete", "essential", "movies", "shadows", "sporting"):
        capa(os.path.join(LOJOU, n + "-1080.jpg"), asset("checkout", n + ".jpg"), **QUADRADA)
    for n in ("complete", "essential", "movies", "movies-signature"):
        capa(os.path.join(EMAILS, n + "-email.jpg"), os.path.join(AQUI, "emails-kashpay", "imagens", n + "-email.jpg"), **EMAIL)
    compartilhar()
    pdf_italia()
    print("pronto")
