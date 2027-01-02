# -*- coding: utf-8 -*-
# Mostra "US$" em vez de "$" nas páginas dos EUA, porque elas também recebem Austrália, Canadá, Nova Zelândia e Irlanda.
# Rodar por último, depois de gerar_upsells.py e gerar_movies.py. Pode rodar mais de uma vez.
# Os geradores dos outros países chamam sem_us() ao ler a página, para continuar trocando só o "$".
import glob, io, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PEQUENO = '<span style="font-size:.4em;letter-spacing:0;vertical-align:.95em;margin-right:.12em">US</span>$'
UPSELL = '<small><span style="font-size:.6em;vertical-align:.5em;margin-right:.1em">US</span>$</small>'

def sem_us(html):
    return html.replace(PEQUENO, '$').replace(UPSELL, '<small>$</small>').replace('US$', '$')

def com_us(html):
    html = sem_us(html)
    partes = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->)', html, flags=re.S | re.I)
    for i in range(0, len(partes), 2):
        p = partes[i]
        p = re.sub(r'(<p class="text-(?:4|6)xl font-medium tracking-\[-[12]px\][^"]*">)\$', lambda m: m.group(1) + PEQUENO, p)
        p = p.replace('<small>$</small>', UPSELL)
        p = re.sub(r'(?<!US)(?<!US</span>)\$(?=\d|<span data-)', 'US$', p)
        partes[i] = p
    return ''.join(partes).replace("return '$'+(c/100)", "return 'US$'+(c/100)")

def paginas():
    r = [os.path.join(RAIZ, p, 'index.html') for p in ('', 'movies', 'thank-you')]
    for pasta in ('collections', 'complete-archive'):
        r += glob.glob(os.path.join(RAIZ, pasta, '**', 'index.html'), recursive=True)
    return r

if __name__ == '__main__':
    for f in paginas():
        with io.open(f, encoding='utf8', newline='') as a: antes = a.read()
        depois = com_us(antes)
        if depois != antes:
            with io.open(f, 'w', encoding='utf8', newline='') as a: a.write(depois)
        print(os.path.relpath(f, RAIZ), depois.count('US$') + depois.count(PEQUENO) + depois.count(UPSELL))
