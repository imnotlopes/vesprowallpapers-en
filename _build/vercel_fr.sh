#!/bin/sh
# Build do projeto vesprowallpapers-fr na Vercel (fr.vesprowallpapers.com).
# ATENÇÃO: o .vercelignore tira a pasta _build do deploy, então a Vercel NÃO acha este arquivo.
# O Build Command do projeto tem estes mesmos passos numa linha só:
#   rm -rf _fr_public && mkdir -p _fr_public && cp -R fr/. _fr_public/ && cp -R assets _fr_public/assets && cp favicon.ico _fr_public/favicon.ico
# Output Directory "_fr_public". Este arquivo serve para testar o build local e como registro.
# Junta as páginas da França (fr/, geradas por _build/gerar_fr.py) com as imagens e fontes comuns.
set -e
rm -rf _fr_public
mkdir -p _fr_public
cp -R fr/. _fr_public/
cp -R assets _fr_public/assets
cp favicon.ico _fr_public/favicon.ico
echo "fr pronto: $(find _fr_public -name index.html | wc -l) páginas"
