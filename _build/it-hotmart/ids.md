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
- Webhook 2.0.0: members.vesprowallpapers.com/api/membros-compra?plataforma=hotmart&chave=… (o dono cola a chave). Leitura em `api/membros-compra.js` (lerHotmart), testada com `node membros-servidor/testar-hotmart.js` no repo BR; precisa ir ao ar antes da primeira venda.
- Pixel 1781303226340709 em cada produto.
- Não confirmado: se quem paga com PayPal compra o upsell com um clique.

## Situação
Página B pronta em rascunho. Faltam os produtos: Hotmart deslogada nos navegadores em 25/12.
