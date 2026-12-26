#!/bin/sh
# Build do projeto vesprowallpapers-it na Vercel (it.vesprowallpapers.com).
# ATENÇÃO: o .vercelignore tira a pasta _build do deploy, então a Vercel NÃO acha este arquivo.
# O Build Command do projeto tem estes mesmos passos numa linha só:
#   rm -rf _it_public && mkdir -p _it_public && cp -R it/. _it_public/ && cp -R assets _it_public/assets && cp favicon.ico _it_public/favicon.ico
# Output Directory "_it_public". Este arquivo serve para testar o build local e como registro.
# Junta as páginas da Itália (it/, geradas por _build/gerar_it.py) com as imagens e fontes comuns.
set -e
rm -rf _it_public
mkdir -p _it_public
cp -R it/. _it_public/
cp -R assets _it_public/assets
cp favicon.ico _it_public/favicon.ico
echo "it pronto: $(find _it_public -name index.html | wc -l) páginas"
