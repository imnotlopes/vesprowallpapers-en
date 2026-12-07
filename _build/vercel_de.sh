#!/bin/sh
# Build do projeto vesprowallpapers-de na Vercel (de.vesprowallpapers.com).
# ATENÇÃO: o .vercelignore tira a pasta _build do deploy, então a Vercel NÃO acha este arquivo.
# O Build Command do projeto tem estes mesmos passos numa linha só:
#   rm -rf _de_public && mkdir -p _de_public && cp -R de/. _de_public/ && cp -R assets _de_public/assets && cp favicon.ico _de_public/favicon.ico
# Output Directory "_de_public". Este arquivo serve para testar o build local e como registro.
# Junta as páginas da Alemanha (de/, geradas por _build/gerar_de.py) com as imagens e fontes comuns.
set -e
rm -rf _de_public
mkdir -p _de_public
cp -R de/. _de_public/
cp -R assets _de_public/assets
cp favicon.ico _de_public/favicon.ico
echo "de pronto: $(find _de_public -name index.html | wc -l) páginas"
