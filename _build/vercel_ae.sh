#!/bin/sh
# Build do projeto vesprowallpapers-ae na Vercel (ae.vesprowallpapers.com).
# ATENÇÃO: o .vercelignore tira a pasta _build do deploy, então a Vercel NÃO acha este arquivo.
# O Build Command do projeto tem estes mesmos passos numa linha só:
#   rm -rf _ae_public && mkdir -p _ae_public && cp -R ae/. _ae_public/ && cp -R assets _ae_public/assets && cp favicon.ico _ae_public/favicon.ico
# Output Directory "_ae_public". Este arquivo serve para testar o build local e como registro.
# Junta as páginas dos Emirados Árabes (ae/, geradas por _build/gerar_ae.py) com as imagens e fontes comuns.
set -e
rm -rf _ae_public
mkdir -p _ae_public
cp -R ae/. _ae_public/
cp -R assets _ae_public/assets
cp favicon.ico _ae_public/favicon.ico
echo "ae pronto: $(find _ae_public -name index.html | wc -l) páginas"
