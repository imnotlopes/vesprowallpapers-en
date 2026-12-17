# KashPay Espanha (EUR, checkout em espanhol), criados em 17/12/2026. Nome do produto com " · ES" (só no painel); nome da oferta sem.
Preços iguais aos da Alemanha (11/12/2026).

| Produto | ID produto | Oferta principal | Checkout | Preço |
|---|---|---|---|---|
| VESPRO™ Essential Collection | cd030c3f-36aa-49fa-815d-4c1872725288 | e659cba5-bfbe-447a-bce3-8a85ff8bbe63 | checkout-1797480848541 | 7,90 € |
| VESPRO™ Complete Collection | 529e0818-7912-44a1-9be0-177e2e7d1c22 | 36275e43-0b0c-4dee-9b35-6853fa3be54a | checkout-1797480866669 | 15,90 € |
| VESPRO™ Complete Collection (Special Offer) | 650bc8f3-c197-4392-afbb-2df578fe8b8c | b848b691-88f8-4a07-b0e7-f2b148ebde5f | checkout-1797480885809 | 11,90 € |
| VESPRO™ Shadows Collection (bump) | bbfbe690-4c2a-4f17-9c0e-0ce80db6b2d1 | d75c4dc0-0d69-44cd-95c3-fe1e2020e652 | checkout-1797480905325 | 3,90 € |
| VESPRO™ Sporting Collection (bump) | 4aa22e30-5513-41cc-a19c-e943dc65ca86 | 551ff710-c55e-4581-94fd-84700f1f942d | checkout-1797480924906 | 3,90 € |
| VESPRO™ Movies (bump) | e361ef58-5400-4bfd-a5d8-8d997da047e2 | 905da4a7-a292-4802-90b3-182f3e7d126b | checkout-1797481480153 | 3,90 € |
| Shadows + Sporting + Movies Bundle (bump) | e2dc9ef0-2fc7-4e98-9051-f447c0b91aa2 | 3746ddc7-9af3-4296-b908-0374d0e9207b | checkout-1797481499039 | 9,90 € |
| VESPRO™ Complete Archive · VIP Access (upsell) | 2e4370e7-b5c6-42aa-9f26-00fcb1e783dd | fe2c1020-e9c5-484c-9e6d-e22850f1e349 | checkout-1797481518407 | 27,90 € |
| VESPRO™ Movies Collection | 36a9980d-f042-4f67-a846-374154bf379d | 587f9493-e737-480f-be17-afc4f489e922 | checkout-1797481537470 | 7,90 € |
| VESPRO™ Movies + Signature Collection | db4bb334-3dd5-4cc1-8e2c-178627793a24 | d2e3f9bb-ebfd-44f6-ab42-a60b8fc2efd0 | checkout-1797481557612 | 15,90 € |
| VESPRO™ Movies + Signature Collection (Special Offer) | 1ce78ed7-015f-4dc1-baf5-70d869e915ee | 0ea531aa-284a-4343-97c7-62f2faa7bbd2 | checkout-1797481577214 | 11,90 € |
| Shadows + Sporting Bundle (bump) | d6fc910e-31e9-44f8-9048-ca950f3325ae | 47a35483-1f40-4067-9c84-cb72dae8507c | checkout-1797481597043 | 5,90 € |

Ofertas do Archive ES (2e4370e7): 27,90 fe2c1020 (principal), 23,90 7b014330-0970-4b4a-b990-0bab9914ff50, 19,90 9a8bee39-1a61-41f2-a776-b3423408c772
Downsell "VESPRO™ Collections + 200 Exclusives" (dentro do Archive ES): 15,90 380584cd-03eb-431e-9d39-53b33b01500f, 12,90 4ea1d174-f435-4beb-9363-b5bf8fd39f96, 11,90 bfaf6a8b-1a69-49e6-9795-d3bdeda370bc

## Checkouts (17/12/2026)
Modelo Stripe Checkout, visual (banner) importado dos checkouts DE de 11/12, em espanhol (Información de contacto, Pagar). Conferidos os 6 no ar.
Bumps (copy aprovada no chat 17/12): Essential/Complete/Special Offer com Shadows, Sporting, Movies (3,90 €, riscado 7,90 €) e "MEJOR OFERTA: Shadows + Sporting + Movies, las 3" (9,90 €, riscado 23,70 €); os 3 de Movies com Shadows, Sporting e "MEJOR OFERTA: Shadows + Sporting, las 2" (5,90 €, riscado 7,80 €).

## Funis de upsell e downsell (17/12/2026)
Upsell: Archive (2e4370e7) na oferta indicada; downsell: Collections + 200 Exclusives. "No, gracias" leva ao downsell.

| Funil | Upsell /u/ | Downsell /u/ |
|---|---|---|
| ES Essential > Archive 27,90 € | 1a619cf8427aa66e | 7129865d3e2475fb |
| ES Special Offer > Archive 23,90 € | eac5f374058024f0 | 1f6a0b43d2bd668c |
| ES Complete > Archive 19,90 € | 6e22e1e4c06c0712 | 1a261added55434e |
| ES Movies > Archive 27,90 € | 38403dffca47a021 | a7a89239a76fe0dd |
| ES Movies + Signature > Archive 19,90 € | 6fc60e130b5a8abb | 92d0b15df9e98c59 |
| ES Movies + Signature Offer > Archive 23,90 € | 278c78a4b303466e | 002099f58fbc7cc3 |

Páginas: https://es.vesprowallpapers.com/complete-archive/<variante>/ e /collections/<variante>/. Códigos ligados em `_build/gerar_es.py`; `es/` gerado sem rascunho.

## E-mail de acesso (17/12/2026, copy aprovada)
Funil "VESPRO ES: acesso na área de membros" 8156e252-95fa-43f6-94fa-0d4e90909e39, ATIVO: 12 passos, um por produto · ES, "Compra aprovada", imediato, assunto "Tus fondos de pantalla VESPRO™ están listos", HTML `acesso` de `_build/emails-kashpay/gerar_emails_es.py`.
Abandono e recusa em espanhol: ainda não criados.

## Pixel
VESPRO Brasil (1781303226340709), InitiateCheckout + Purchase, nos 12 produtos ES (conferido). O Access Token (CAPI) o dono cola em cada produto.

## Vercel (17/12/2026)
Projeto vesprowallpapers-es (repo imnotlopes/vesprowallpapers-en), ramo de produção ingles-stripe, build igual a `_build/vercel_es.sh`, saída `_es_public`. Domínio es.vesprowallpapers.com; CNAME `es` -> e8b93d9ddaadef62.vercel-dns-017.com. criado na Hostinger em 17/12/2026; no ar com HTTPS (páginas, preços e links /u/ conferidos).
