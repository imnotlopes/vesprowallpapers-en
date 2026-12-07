#!/bin/sh
# Build do projeto vesprowallpapers-uk na Vercel (uk.vesprowallpapers.com).
# Configuração do projeto: Build Command "sh _build/vercel_uk.sh", Output Directory "_uk_public".
# Junta as páginas do Reino Unido (uk/, geradas por _build/gerar_uk.py) com as imagens e fontes comuns.
set -e
rm -rf _uk_public
mkdir -p _uk_public
cp -R uk/. _uk_public/
cp -R assets _uk_public/assets
cp favicon.ico _uk_public/favicon.ico
echo "uk pronto: $(find _uk_public -name index.html | wc -l) páginas"
