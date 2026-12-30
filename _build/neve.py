"""Neve de Natal: assets/natal/neve.js (cópia do arquivo do Brasil, landing Impasto/assets/natal/neve.js).
Uso, dentro de "SITES\\landing Impasto inglês":   python _build/neve.py
Coloca a neve nas páginas que não vêm do Brasil: index.html, movies/ e thank-you/.
gerar.py e gerar_movies.py também chamam com_neve() no fim, para a neve continuar lá quando gerar de novo.
Os upsells (complete-archive/, collections/) já recebem a neve das páginas do Brasil pelo gerar_upsells.py.
Reino Unido, Alemanha, Espanha e Emirados copiam das páginas dos EUA: rode este e depois gerar_uk/de/es/ae.
O script some sozinho da tela depois de 27/12; para tirar a linha das páginas, esvazie TAG e gere de novo.
"""
import io, os

TAG = '<script defer src="{p}assets/natal/neve.js?v=3"></script>\n'


def com_neve(html, prefixo=''):
    if not TAG or 'natal/neve.js' in html:
        return html
    if html.count('\n</head>') != 1:
        raise SystemExit('neve.py: não achei um </head> só na página')
    return html.replace('\n</head>', '\n' + TAG.format(p=prefixo) + '</head>', 1)


if __name__ == '__main__':
    RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for rel, prefixo in [('index.html', ''), ('movies/index.html', '../'), ('thank-you/index.html', '../')]:
        p = os.path.join(RAIZ, rel)
        html = io.open(p, encoding='utf8', newline='').read()
        novo = com_neve(html, prefixo)
        if novo != html:
            io.open(p, 'w', encoding='utf8', newline='').write(novo)
        print(rel, 'com neve')
