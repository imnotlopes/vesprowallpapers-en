#!/bin/sh
# Build do projeto vesprowallpapers-es na Vercel (es.vesprowallpapers.com).
# ATENÇÃO: o .vercelignore tira a pasta _build do deploy, então a Vercel NÃO acha este arquivo.
# O Build Command do projeto tem estes mesmos passos numa linha só:
#   rm -rf _es_public && mkdir -p _es_public && cp -R es/. _es_public/ && cp -R assets _es_public/assets && cp favicon.ico _es_public/favicon.ico
# Output Directory "_es_public". Este arquivo serve para testar o build local e como registro.
# Junta as páginas da Espanha (es/, geradas por _build/gerar_es.py) com as imagens e fontes comuns.
set -e
rm -rf _es_public
mkdir -p _es_public
cp -R es/. _es_public/
cp -R assets _es_public/assets
cp favicon.ico _es_public/favicon.ico
echo "es pronto: $(find _es_public -name index.html | wc -l) páginas"
