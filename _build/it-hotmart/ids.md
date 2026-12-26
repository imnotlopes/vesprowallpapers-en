# Itália, página B: Hotmart (teste A/B do checkout)

A = it.vesprowallpapers.com/ (KashPay, cartão). B = it.vesprowallpapers.com/b/ (Hotmart: PayPal, Apple Pay e cartão).
Pedido do dono em 25/12/2026. Página gerada por `_build/gerar_it_b.py` (lê it/, escreve it/b/). Rodar sempre depois do `gerar_it.py`.

## Produtos a criar (nomes iguais aos da KashPay: a área de membros libera pelo nome)
| Produto | Preço | Onde entra |
|---|---|---|
| VESPRO™ Essential Collection | 7,90 € | landing |
| VESPRO™ Complete Collection | 15,90 € (oferta especial 11,90 €) | landing e pop-up |
| VESPRO™ Movies Collection | 7,90 € | /movies/ (bump 3,90 €) |
| VESPRO™ Movies + Signature Collection | 15,90 € (oferta especial 11,90 €) | /movies/ e pop-up |
| VESPRO™ Shadows Collection | 3,90 € | bump |
| VESPRO™ Sporting Collection | 3,90 € | bump |
| Shadows + Sporting + Movies Bundle | 9,90 € | bump |
| Shadows + Sporting Bundle | 5,90 € | bump dos funis de Movies |
| VESPRO™ Complete Archive · VIP Access | 27,90 / 23,90 / 19,90 € | upsell |
| VESPRO™ Collections + 200 Exclusives | 15,90 / 12,90 / 11,90 € | downsell |

## Ajustes no painel (regras lidas na ajuda da Hotmart em 25/12/2026)
- Precificação em EUR, marcar "Incluir imposto" (sem isso o IVA entra por cima do preço e o checkout cobra mais que a página).
- Página de pagamento: ligar PayPal e Apple Pay além do cartão. Google Pay e Klarna não aceitam order bump.
- Taxa: 9,9% + 0,10 € até 15 €; 9,9% + 1,00 € acima de 15 €. Comissão em moeda diferente da compra sai mais cara (20% nas compras pequenas).
- Funil de Vendas: só com produto aprovado; upsell = /b/complete-archive/<versão>/, downsell = /b/collections/<versão>/, fim = /b/grazie/. O botão da página é o widget da Hotmart (conferir o código com o WIDGET do gerador).
- Webhook 2.0.0: members.vesprowallpapers.com/api/membros-compra?hotmart=… (o dono cola a chave). Leitura em `api/membros-compra.js` (lerHotmart), testada com `node membros-servidor/testar-hotmart.js` no repo BR; precisa ir ao ar antes da primeira venda.
- Pixel 1781303226340709 em cada produto.
- Funil de Vendas aceita PayPal (opção ligada nos 6). Apple Pay no funil só existe nos EUA, ficou desligado.

## Produtos criados em 26/12/2026 (conta do dono; enviados à análise com o "Pode finalizar" dele)
| Produto | ID | Link de pagamento | Ofertas (código) | Reembolso |
|---|---|---|---|---|
| VESPRO™ Essential Collection | 9423984 | K109193754W | 7,90 `2w0itawh` | 15 dias |
| VESPRO™ Complete Collection | 9424491 | N109194463J | 15,90 `fgp77a8j` · 11,90 `jgsszg32` | 30 dias |
| VESPRO™ Movies Collection | 9424497 | J109194470Q | 7,90 `3vnkcikt` · bump 3,90 `x4l8z7wf` | 15 dias |
| VESPRO™ Movies + Signature Collection | 9424502 | F109194478B | 15,90 `75zwrc22` · 11,90 `ytmnj6qm` | 30 dias |
| VESPRO™ Shadows Collection | 9424509 | | 3,90 `fhm16dl9` | 15 dias |
| VESPRO™ Sporting Collection | 9424549 | | 3,90 `fwtejopw` | 15 dias |
| Shadows + Sporting Bundle | 9424564 | | 5,90 `s3gr11gb` | 15 dias |
| Shadows + Sporting + Movies Bundle | 9424570 | | 9,90 `38pdb2kb` | 15 dias |
| VESPRO™ Complete Archive · VIP Access | 9424579 | | 27,90 `fad9mxlx` · 23,90 `q106xsth` · 19,90 `le3me6ik` | 15 dias |
| VESPRO™ Collections + 200 Exclusives | 9424601 | | 15,90 `x9iazxgr` · 12,90 `mlu0e72i` · 11,90 `gbsnqa1n` | 15 dias |

- Capas novas: BR `oil wallpaper/capas/_gerador-hotmart/saida/`. Conteúdo de todos: `_pesquisa-italia/VESPRO-Accesso.pdf` (como entrar na área de membros).
- Reembolso mínimo na União Europeia é 15 dias (a página diz 7 em Essential, Movies e upsells).
- Checkout: só cartão, PayPal e Apple Pay. Klarna, Pay by Bank e SEPA desligados (escondiam o PayPal atrás de "Mostra di più"); sem celular e sem cupom; suporte support@vesprowallpapers.com; fatura HTM*HT VESPRO.
- O checkout mostra "Autore: Sofia Muller" (nome público da conta na Hotmart). Trocar é configuração da conta: decisão do dono.

## Bumps e pixel (26/12/2026)
- Os 10 produtos foram aprovados pela Hotmart (Vendas ativas).
- Página de checkout "VESPRO IT" publicada como padrão nos 4 produtos da landing, celular e computador (são versões separadas: "Copiar celular"). Só aparece com `&checkoutMode=10` no link.
- Essential e Complete: Shadows, Sporting, Movies 3,90 € e o combo das 3. Movies e Movies + Signature: Shadows, Sporting e o combo das 2. Nenhum vem marcado.
- Pixel 1781303226340709 (envio via WEB, vendas com o valor da transação e visitas no pagamento) em Essential, Complete, Movies, Movies + Signature, Archive e Collections. API de Conversão pede token: o dono cola.
- Conferido no checkout público, país Itália: preço com IVA incluído, bumps em italiano, PayPal e cartão, sem pedir celular.

## Funis de venda (criados em 26/12/2026, ATIVOS desde 26/12/2026; páginas de upsell da B no ar)
| Funil | ID | Upsell | Downsell | Versão da página |
|---|---|---|---|---|
| IT Essential 7,90 | 316555 | 27,90 | 15,90 | essential |
| IT Complete 15,90 | 316556 | 19,90 | 11,90 | complete |
| IT Complete oferta 11,90 | 316557 | 23,90 | 12,90 | complete-offer |
| IT Movies 7,90 | 316558 | 27,90 | 15,90 | movies |
| IT Movies Signature 15,90 | 316559 | 19,90 | 11,90 | movies-signature |
| IT Movies Sig oferta 11,90 | 316560 | 23,90 | 12,90 | movies-signature-offer |

## Situação (26/12/2026, "Sobe" do dono)
Página B no ar com os checkouts da Hotmart, 6 funis ativos, webhook ligado.
Webhook "VESPRO IT - Area de membros": versão 2.0.0, só os 10 produtos IT, eventos aprovada, completa, reembolsada e chargeback. Endereço `members.vesprowallpapers.com/api/membros-compra?hotmart=CHAVE`, com um parâmetro só: a Hotmart troca o "&" por "&amp;" e a chave não chega. Teste do painel: 4 avisos, todos 200.
Falta: compra de teste real (acesso, bump, upsell com PayPal, pixel).
Trackify: é outro webhook, com o Hottok (o dono cola). Não conflita: o sck da página B fica e o Trackify acha o visitante pelo xcod.
