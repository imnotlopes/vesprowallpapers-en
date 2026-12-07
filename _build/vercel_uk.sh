#!/bin/sh
# Build do projeto vesprowallpapers-uk na Vercel (uk.vesprowallpapers.com).
# ATENÇÃO: o .vercelignore tira a pasta _build do deploy, então a Vercel NÃO acha este arquivo.
# O Build Command do projeto tem estes mesmos passos numa linha só:
#   rm -rf _uk_public && mkdir -p _uk_public && cp -R uk/. _uk_public/ && cp -R assets _uk_public/assets && cp favicon.ico _uk_public/favicon.ico
# Output Directory "_uk_public". Este arquivo serve para testar o build local e como registro.
# Junta as páginas do Reino Unido (uk/, geradas por _build/gerar_uk.py) com as imagens e fontes comuns.
set -e
rm -rf _uk_public
mkdir -p _uk_public
cp -R uk/. _uk_public/
cp -R assets _uk_public/assets
cp favicon.ico _uk_public/favicon.ico
echo "uk pronto: $(find _uk_public -name index.html | wc -l) páginas"
