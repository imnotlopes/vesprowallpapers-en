# -*- coding: utf-8 -*-
"""Imagens da página da Mundpay (/wallpapers/): só pinturas da coleção sem personagem, sem pessoa real e sem marca de terceiros.
Lê as artes originais em `landing Impasto/oil wallpaper/video-membros/mundpay` e grava em assets/ com a marca d'água nova.
    python -X utf8 _build/mundpay_imagens.py"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OIL = 'C:/Users/Familia/Desktop/SITES/landing Impasto/oil wallpaper'
M = OIL + '/video-membros/mundpay/'
sys.path.insert(0, OIL + '/_marca-dagua')
from marca_nova import marca
A = RAIZ + '/assets/'
N = json.load(open(M + 'desk/nomes.json'))
CEL = {a['n']: a['id'] for s in json.load(open(M + 'galeria-signature.json', encoding='utf8'))['secoes'] if s['tela'] == 'celular' for a in s['artes']}
# número no site -> nome na coleção (desktop, 16:9)
DESK = {60: 'Tiger and Panther Swimming', 61: 'Shark in a School of Fish', 62: 'Tall Ship on the Open Sea', 63: 'Tiger Crossing the Stream', 64: 'Golf by the Alpine Lake', 65: 'Red Seaplane over the Ocean',
        66: 'Superyacht at Sunset', 67: 'Lake House Deck at Golden Hour', 68: 'Living Room with a Sea View', 69: 'Tennis Court and Yacht at Night', 70: 'Skiers on a Snowy Mountain'}
# celular 9:16; o segundo valor diz de onde cortar na altura (0 = topo, 1 = base)
FONE = {24: ('Panther by the Fountain', 1), 25: ('Golf by the Alpine Lake', 1), 26: ('Tall Ship on the Open Sea', .5), 27: ('Northern Lights', .6), 28: ('Skiers on a Snowy Mountain', .5),
        30: ('Penguin Walking to the Mountains', .6), 31: ('Portofino Harbour', .7)}


def corta(im, prop, y=.5):
    w, h = im.size
    if w / h > prop: n = round(h * prop); x = (w - n) // 2; return im.crop((x, 0, x + n, h))
    n = round(w / prop); t = round((h - n) * y); return im.crop((0, t, w, t + n))


def grava(im, pasta, n, larg, q):
    im.resize((larg, round(larg * im.height / im.width)), Image.LANCZOS).save(f'{A}{pasta}/{n:02d}.webp', quality=q, method=6)


for n, nome in DESK.items():
    im = corta(Image.open(M + N[nome]).convert('RGB'), 16 / 9).resize((1672, 941), Image.LANCZOS); im = marca(im)
    for p, l, q in (('desktop', 1672, 80), ('desktop/800', 800, 80), ('desktop/400', 400, 80), ('desktop/340', 340, 80)): grava(im, p, n, l, q)
for n, (nome, y) in FONE.items():
    im = corta(Image.open(f'{OIL}/video-membros/v2/cache-artes/{CEL[nome]}.jpg').convert('RGB'), 9 / 16, y).resize((720, 1280), Image.LANCZOS); im = marca(im)
    for p, l, q in (('celular', 720, 80), ('celular/400', 400, 80), ('celular/340', 340, 80), ('celular/thumb', 240, 80), ('celular/mini', 120, 80)): grava(im, p, n, l, q)

# antes e depois: a mesma foto do quarto, com as duas telas trocadas
B = Image.open(A + 'antes-depois/depois.webp').convert('RGB')
TELAS = [((381, 18), (1020, 16), (1013, 373), (391, 373)), ((518, 383), (874, 380), (886, 610), (511, 610))]


def quadro(src, q):
    """Encaixa src (imagem) no quadrilátero q; devolve imagem e máscara do tamanho da foto."""
    w, h = src.size; lin = []; res = []
    for (X, Y), (x, y) in zip(q, ((0, 0), (w, 0), (w, h), (0, h))):
        lin += [[X, Y, 1, 0, 0, 0, -x * X, -x * Y], [0, 0, 0, X, Y, 1, -y * X, -y * Y]]; res += [x, y]
    k = np.linalg.solve(np.array(lin, float), np.array(res, float))
    im = src.transform(B.size, Image.PERSPECTIVE, k, Image.BICUBIC)
    m = Image.new('L', (B.width * 4, B.height * 4)); ImageDraw.Draw(m).polygon([(X * 4, Y * 4) for X, Y in q], fill=255)
    return im, m.resize(B.size, Image.LANCZOS)


def liso():
    y, x = np.mgrid[0:360, 0:640] / np.array([360., 640.])[:, None, None]
    a, b = np.array([38, 74, 120.]), np.array([126, 164, 196.]); t = np.clip(.15 + .75 * y + .15 * x, 0, 1)[..., None]
    return Image.fromarray((a * (1 - t) + b * t).astype(np.uint8))


def monta(src, nome, luz=.94):
    im = B.copy()
    for i, q in enumerate(TELAS):
        prop = 16 / 9 if i == 0 else 16 / 10.2
        t, m = quadro(corta(src, prop).point(lambda v: round(v * luz)), q)
        im.paste(t, (0, 0), m)
    w = marca(im); mt = Image.new('L', B.size)
    for q in TELAS: mt.paste(255, (0, 0), quadro(src, q)[1])
    fim = B.copy(); fim.paste(w, (0, 0), mt)   # a marca d'água já existe fora das telas: só completa dentro delas
    # corta a mesa (objetos com estampa) e escurece o canto esquerdo
    c = fim.crop((131, 0, 1269, 640)); esc = Image.new('L', c.size, 0); d = ImageDraw.Draw(esc)
    for x in range(260): d.line((x, 0, x, 640), fill=round(255 * min(1, (260 - x) / 120)))
    c.paste((7, 9, 9), (0, 0), esc.filter(ImageFilter.GaussianBlur(6)))
    c.save(f'{A}antes-depois/{nome}.webp', quality=86, method=6); c.resize((820, 461), Image.LANCZOS).save(f'{A}antes-depois/{nome}-820.webp', quality=84, method=6); return c


a = monta(liso(), 'mp-antes'); d = monta(Image.open(M + N['Panther by the Fountain']).convert('RGB'), 'mp-depois')
# imagem de compartilhamento
og = corta(Image.open(M + N['Panther by the Fountain']).convert('RGB'), 1200 / 630).resize((1200, 630), Image.LANCZOS); marca(og).save(A + 'og/vespro-mp-1200x630.jpg', quality=86)
# conversa real, só a parte da reação
c5 = Image.open(A + 'depoimentos/chat-5.webp').convert('RGB'); W, H = c5.size; print('chat-5', c5.size); c5.crop((0, round(H * .293), W, H)).save(A + 'depoimentos/mp-chat-5.webp', quality=88)
s = Image.new('RGB', (1900, 1500)); s.paste(a.resize((940, 529)), (0, 0)); s.paste(d.resize((940, 529)), (955, 0))
for i, n in enumerate(DESK): s.paste(Image.open(f'{A}desktop/340/{n}.webp').convert('RGB').resize((310, 174)), ((i % 6) * 316, 540 + (i // 6) * 180))
for i, n in enumerate(FONE): s.paste(Image.open(f'{A}celular/340/{n}.webp').convert('RGB').resize((260, 462)), (i * 266, 910))
s.save(M + 'ver/imagens.jpg', quality=88); x = Image.open(A + 'depoimentos/mp-chat-5.webp'); print(x.size); x.convert('RGB').save(M + 'ver/chat5.jpg')
