"""Gera as páginas de upsell dos EUA (KashPay, dólar), uma por checkout.

A fonte é complete-archive/index.html. Edite só ela e rode:
    python complete-archive/gerar_versoes.py

Cria uma pasta por versão: essential, complete-offer, complete. Cada pasta é a
"URL da página externa" da etapa de upsell do funil da KashPay desse produto.
A página detecta a versão pelo endereço e usa preços e link da KashPay de window.VERSOES.
"""
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
VERSOES = ["essential", "complete-offer", "complete"]

with open(os.path.join(AQUI, "index.html"), encoding="utf-8") as f:
    fonte = f.read()

# a página fica uma pasta mais funda: ../assets vira ../../assets
pagina = re.sub(r"(?<![./\w])\.\./", "../../", fonte)
aviso = "<!-- GERADO por complete-archive/gerar_versoes.py a partir de complete-archive/index.html. Não edite aqui. -->\n"
pagina = pagina.replace("<!doctype html>\n", "<!doctype html>\n" + aviso, 1)

for v in VERSOES:
    pasta = os.path.join(AQUI, v)
    os.makedirs(pasta, exist_ok=True)
    with open(os.path.join(pasta, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(pagina)
    print("gerado:", f"complete-archive/{v}/index.html")
