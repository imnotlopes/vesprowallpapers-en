# KashPay França (EUR, checkout em francês), criados em 21/12/2026. Nome do produto com " · FR" (só no painel); nome da oferta sem.
Preços iguais aos da Alemanha (11/12/2026). Integração Stripe PJ 100% (a única que aparece); o checkout novo abriu normal em 21/12 (sem o erro 503 da Espanha).
Links de checkout em checkout.kashpay.com (o painel mostra .com.br; os dois abrem o mesmo checkout).

| Produto | ID produto | Oferta principal | Checkout | Preço |
|---|---|---|---|---|
| VESPRO™ Essential Collection | 76ad6c5c-8edd-4fae-94cf-440f53f01dfe | d08ae1bb-8dbe-4742-92a8-73e55c5f7b17 | checkout-1797830945131 | 7,90 € |
| VESPRO™ Complete Collection | 7a784e37-5fb6-4640-af0a-1528d01be3e9 | 6bba616e-aa95-44e8-a7f3-5f849fe99940 | checkout-1797831123589 | 15,90 € |
| VESPRO™ Complete Collection (Special Offer) | 0818b884-9da8-4e0f-8361-abe7b691ea33 | b596bdba-fbb3-4888-8914-4f077b9aa897 | checkout-1797831141434 | 11,90 € |
| VESPRO™ Shadows Collection (bump) | 1cf21140-d8ec-42a2-bceb-5fd015feebc3 | 9ce64b64-e9dc-497a-9d0b-e90613c82c01 | checkout-1797831160931 | 3,90 € |
| VESPRO™ Sporting Collection (bump) | 6823371e-b7e9-441d-a549-b7078076c649 | 8d6565cb-23e7-4c28-beaf-3fbc35b7c890 | checkout-1797831180216 | 3,90 € |
| VESPRO™ Movies (bump) | c84ebc3b-0408-46f5-9405-d7b963cde7dd | 2b1f44e8-eb88-46c2-876e-a4aca4bd502b | checkout-1797831200995 | 3,90 € |
| Shadows + Sporting + Movies Bundle (bump) | c96ad769-2070-41af-8af6-f0650d646297 | f0b48198-962d-4b89-946b-79c61c827144 | checkout-1797831220247 | 9,90 € |
| VESPRO™ Complete Archive · VIP Access (upsell) | b2aa8d9f-498e-4314-b6bc-e05527af6e8b | b62845eb-d958-4248-b67d-ae23bc9838b7 | checkout-1797831253387 | 27,90 € |
| VESPRO™ Movies Collection | b48d37ad-5cb4-4e1c-8f34-fd189a0b3733 | 00871e2a-5650-4a95-8bcc-288a26f420fd | checkout-1797831274119 | 7,90 € |
| VESPRO™ Movies + Signature Collection | 200774ad-4554-423e-880b-a4bce5886e7e | 470b461a-cf2f-487c-b458-875553188096 | checkout-1797831294009 | 15,90 € |
| VESPRO™ Movies + Signature Collection (Special Offer) | 26499c65-2034-4b9e-96d2-d7a3ee2ddd44 | 2ecaaea4-d71d-4b15-950b-170f63d6da1d | checkout-1797831320972 | 11,90 € |
| Shadows + Sporting Bundle (bump) | 3efca5fc-0e02-47b0-825e-dca2b2b34de7 | b39f8c79-80b1-4d89-9cc9-f6ab7d7e71d1 | checkout-1797831346776 | 5,90 € |

Ofertas do Archive FR (b2aa8d9f): 27,90 b62845eb (principal), 23,90 090d2e86-c61c-48cc-bf3d-80e25049a7a8, 19,90 65ec9d0f-21b9-406c-9ce5-70f921769ac6
Downsell "VESPRO™ Collections + 200 Exclusives" (dentro do Archive FR, capa das coleções): 15,90 bf88dbfd-e8d7-40ca-af1b-c78e384398fa, 12,90 966b518f-49f9-4342-96a3-7adb32568724, 11,90 03e8f7f7-55f7-418b-bc5d-47266cfba6ed

## Checkouts (21/12/2026)
Modelo Stripe Checkout, visual (banner) importado dos checkouts DE de 11/12, em francês (Informations de contact, Payer). Os 6 conferidos no ar em checkout.kashpay.com: abrem sem erro, em francês, com o preço certo.
Bumps (copy aprovada 21/12, textos em `bumps.md`): colocados e conferidos no ar nos 6.
- Essential, Complete, Special Offer: Shadows, Sporting, Movies (+3,90 €, riscado 7,90 €) e combo das 3 (+9,90 €, riscado 23,70 €).
- Movies, Movies + Signature, MS Offer: Shadows, Sporting e combo das 2 (+5,90 €, riscado 7,80 €).
Editor (checkout-builder?checkout=...&template=stripe): Essential 8d498d2e-4c68-402b-b70a-e4793c02f410, Complete 91663a76-0093-4467-880f-47b73387b423, Special Offer 2c4f9dfd-d492-4370-b753-1adb76a42c83, Movies 7fb89e40-b93d-4bfb-87b6-cffe1a39c751, Movies + Signature 78eafd99-8dd8-48e6-b3a2-1eccf12bf345, MS Offer 60bb3840-d59e-4fec-8f5d-0966dbf00a0d.

## Funis de upsell e downsell (21/12/2026, os 6 ATIVOS)
Upsell: Archive (b2aa8d9f) na oferta indicada; downsell: Collections + 200 Exclusives. Recusa ("Non, merci") leva ao downsell.

| Funil | Upsell /u/ | Downsell /u/ |
|---|---|---|
| FR Essential > Archive 27,90 € (downsell 15,90 €) | fa668926f7877942 | e7dfa5d889a063ab |
| FR Special Offer > Archive 23,90 € (downsell 12,90 €) | 5560888eeb27ddb7 | 30be98a882a15498 |
| FR Complete > Archive 19,90 € (downsell 11,90 €) | d1159bd1b2197529 | 36482b13146d5dd0 |
| FR Movies > Archive 27,90 € (downsell 15,90 €) | ea4a1916424632c1 | 82ce1069887a67d7 |
| FR Movies + Signature > Archive 19,90 € (downsell 11,90 €) | 644ee198d09a20fb | 7683fe2e5f2fd53f |
| FR Movies + Signature Offer > Archive 23,90 € (downsell 12,90 €) | cefd70e0ba3414ce | e6f81c53d67fe973 |

Páginas: https://fr.vesprowallpapers.com/complete-archive/<variante>/ e /collections/<variante>/. Códigos ligados em `_build/gerar_fr.py`; `fr/` gerado sem rascunho (6 checkouts e 84 links /u/, igual ao de/).

## Pixel
VESPRO Brasil (1781303226340709), InitiateCheckout + Purchase, nos 12 produtos FR. O Access Token (CAPI) o dono cola em cada produto.

## E-mails
HTML em `_build/emails-kashpay/fr/` (gerar_emails_fr.py), copy aprovada 21/12. Funis criados e ATIVOS em 21/12/2026 (remetente VESPRO™ / support@vesprowallpapers.com, fundo #e9e6e0):
- VESPRO FR: acesso na área de membros 9353aaec-d956-493b-abfd-27edba4fa5fe: 12 passos (um por produto · FR), Compra aprovada, imediato, assunto "Vos fonds d’écran VESPRO™ sont prêts".
- VESPRO FR: checkout abandonado 246250b5-37c0-46ec-9ebc-70c5db52a67b: 12 e-mails (30 min "Vos fonds d’écran VESPRO™ vous attendent", 1 dia "Vous hésitez encore ?"), param se comprar.
- VESPRO FR: pagamento recusado dcc32965-56b5-4c3e-98b7-a258524e480c: 6 e-mails 10 min "Votre paiement n’est pas passé", param se comprar.

## Vercel (21/12/2026)
Projeto vesprowallpapers-fr (repo imnotlopes/vesprowallpapers-en), ramo de produção ingles-stripe, build igual a `_build/vercel_fr.sh`, saída `_fr_public`. Deploy no ar em vesprowallpapers-fr.vercel.app (commit 562e4a1, páginas em francês conferidas). Domínio fr.vesprowallpapers.com adicionado no projeto; CNAME `fr` -> 418336965b8145e9.vercel-dns-016.com. criado na Hostinger em 21/12/2026; no ar com HTTPS em https://fr.vesprowallpapers.com (fr-FR, preços 7,90/15,90/11,90 €, checkouts FR, links /u/ em kashpay.com e upsell/downsell iguais ao de/ conferidos).

## Falta
Entrega na área de membros: o webhook members.vesprowallpapers.com/api/membros-compra está ativo com 3 eventos e "Todos os produtos" (conferido 21/12), e as ofertas FR têm os mesmos nomes em inglês que o webhook reconhece. Não testado com compra real.
Anúncios (rascunho em landing Impasto/_pesquisa-franca/anuncios-fr.md, sem ok) e o Access Token da CAPI nos produtos FR (o dono cola).
