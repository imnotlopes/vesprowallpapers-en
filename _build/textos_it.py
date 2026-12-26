# Tradução das páginas dos EUA para o italiano da Itália (it-IT). Tratamento "tu", sem travessões.
# Chave = texto da página dos EUA como aparece entre as tags (espaços juntados), já com o preço em euro e com os preços da
# Alemanha (PRECOS do gerar_it.py, ex.: 7,90 €). Mesmas chaves do textos_fr.py.
# Nomes de produto ficam em inglês (Essential Collection, Complete Collection, Complete Archive, Signature Collection,
# Shadows, Sporting, VESPRO Movies™), iguais aos da KashPay e da área de membros. Coleção = feminino (la Essential, la Complete).
# "Impasto" em italiano também é massa de pão: na frase de venda usar "pennellate dense e materiche"; "tecnica a impasto" só como técnica.
# Headline: "Transforme sua tela em uma pintura" = "Trasforma il tuo schermo in un dipinto" (tradução fiel, não mudar).

# parágrafos da frase que acende palavra por palavra ('|' = quebra de linha)
FRASE_ANIMADA = [
    'L’idea non è mai stata fare “l’ennesimo sfondo”.',
    'Ogni opera deve sembrare un vero dipinto: pennellate dense, materia, ombra, luce e tantissima profondità.',
    'Quel tipo di immagine che ti fa guardare due volte, perché sembra che dentro lo schermo ci sia un quadro.',
    'E visto che passiamo quasi tutta la giornata davanti al computer e al telefono...|tanto vale che sia bello.',
]

TEXTOS = {
    # ===== página principal (index) e Movies =====
    'VESPRO | 75 Oil Painting Wallpapers': 'VESPRO | 75 sfondi dipinti a olio',
    'VESPRO | Movie Wallpapers in Oil Painting': 'VESPRO | Sfondi di film dipinti a olio',
    'Turn your screen into a': 'Trasforma il tuo schermo in un',
    'painting': 'dipinto',
    '75 wallpapers painted in impasto oil, made to look truly beautiful on your laptop and phone.':
        '75 sfondi dipinti a olio con pennellate dense e materiche, pensati per essere davvero belli sul tuo computer e sul tuo smartphone.',
    'Texture, brushstrokes and colors that make your screen feel brand new.':
        'Materia, pennellate e colori che fanno sembrare nuovo il tuo schermo.',
    '80+ scenes from films and series that defined an era, painted in impasto oil for your laptop and phone.':
        'Più di 80 scene di film e serie che hanno segnato un’epoca, dipinte a olio con pennellate dense e materiche per il tuo computer e il tuo smartphone.',
    'Texture, brushstrokes and that cinematic light that makes your screen feel brand new.':
        'Materia, pennellate e quella luce da cinema che fa sembrare nuovo il tuo schermo.',
    'GET THE COLLECTION FOR 7,90 €': 'VOGLIO LA COLLEZIONE A 7,90 €',
    'Instant download · Mac, Windows, iPhone and Android · one-time payment':
        'Download immediato · Mac, Windows, iPhone e Android · pagamento unico',
    'A few of our': 'Alcuni dei nostri',
    'favorites': 'preferiti',
    'Here is a taste of what is inside the collection.': 'Un assaggio di quello che trovi nella collezione.',
    'On the site they are compressed. When you download, you get everything at full resolution.':
        'Sul sito sono compressi. Quando li scarichi, ricevi tutto a piena risoluzione.',
    'Laptop': 'Computer',
    'Phone': 'Smartphone',
    'And these are just a few.': 'E questi sono solo alcuni.',
    '75 paintings in the Essential and 150 in the Complete.': '75 dipinti nella Essential e 150 nella Complete.',
    '80+ movie artworks in VESPRO Movies™, plus 150 wallpapers in the VESPRO Signature Collection™.':
        'Più di 80 opere di cinema in VESPRO Movies™, e in più 150 sfondi nella VESPRO Signature Collection™.',
    'I WANT TO SEE THEM ALL': 'VOGLIO VEDERLI TUTTI',
    'It changes more than you': 'Cambia più di quanto',
    'think.': 'pensi.',
    'Drag to the side and compare.': 'Trascina di lato e confronta.',
    'On one side, a regular wallpaper.': 'Da una parte, uno sfondo qualunque.',
    'On the other, one of the paintings from the collection.': 'Dall’altra, uno dei dipinti della collezione.',
    'Before': 'Prima',
    'After': 'Dopo',
    'I WANT MY SCREEN TO LOOK LIKE THIS': 'VOGLIO IL MIO SCHERMO COSÌ',
    'What is in the': 'Cosa c’è nella',
    'collection': 'collezione',
    '75 artworks': '75 opere',
    'Paintings in different styles and compositions, all with the impasto oil look.':
        'Dipinti di stili e composizioni diverse, tutti con l’effetto della pittura a olio materica.',
    'Darker, lighter, classic, abstract and plenty that look incredible on a big screen.':
        'Più scuri, più chiari, classici, astratti, e tanti che su uno schermo grande sono incredibili.',
    '80+ movie artworks': 'Più di 80 opere di cinema',
    'Scenes from films and series that defined an era, all repainted in impasto oil.':
        'Scene di film e serie che hanno segnato un’epoca, tutte ridipinte a olio con pennellate materiche.',
    'Mafia, casinos, the perfect heist, a hero in the city at night and plenty that look incredible on a big screen.':
        'Mafia, casinò, il colpo perfetto, un eroe nella città di notte, e tante che su uno schermo grande sono incredibili.',
    'All in 4K': 'Tutto in 4K',
    'The laptop versions come in 3840 × 2160.': 'Le versioni per computer sono in 3840 × 2160.',
    'Sharp on a MacBook, a Windows laptop or a monitor.': 'Nitide su un MacBook, un portatile Windows o un monitor.',
    'Phone versions included': 'Versioni smartphone incluse',
    'The same artworks, adapted for a vertical screen.': 'Le stesse opere, adattate allo schermo verticale.',
    'Not just the image cut down the middle.': 'Non la solita immagine tagliata a metà.',
    'Download and go': 'Scarichi ed è fatta',
    'As soon as your payment is approved, you get access.': 'Appena il pagamento è approvato, hai accesso a tutto.',
    'Files are sorted by format, so your folders never turn into a mess.':
        'I file sono divisi per formato, così le tue cartelle non diventano mai un caos.',
    'The Vespro': 'La',
    'community': 'community Vespro',
    'People who have already upgraded their screens and sent us a photo.':
        'Persone che hanno già dato un nuovo volto al loro schermo e ci hanno mandato una foto.',
    'Send yours and it goes up on the wall.': 'Manda la tua e finisce sul muro.',
    'Customer photo': 'Foto di un cliente',
    'Took a photo of your screen? Send it to us on WhatsApp and we will add it to the wall.':
        'Hai fatto una foto al tuo schermo? Mandacela su WhatsApp e la aggiungiamo al muro.',
    'I WANT MINE': 'VOGLIO IL MIO',
    'Choose your': 'Scegli la tua',
    'It is a one-time payment.': 'È un pagamento unico.',
    'No subscription, no monthly fee and no recurring charges.': 'Niente abbonamento, niente canone mensile e nessun addebito ricorrente.',
    'Essential Collection': 'Essential Collection',
    'For those who just want the art, simple as that.': 'Per chi vuole solo l’arte, semplicemente.',
    'One-time payment': 'Pagamento unico',
    '75 wallpapers': '75 sfondi',
    '4K laptop version': 'Versione 4K per computer',
    'Phone version': 'Versione smartphone',
    'Mac, Windows, iPhone and Android': 'Mac, Windows, iPhone e Android',
    'Instant download': 'Download immediato',
    'Lifetime access': 'Accesso a vita',
    '7-day guarantee': 'Garanzia di 7 giorni',
    'GET THE ESSENTIAL': 'PRENDO LA ESSENTIAL',
    'Most popular': 'La più scelta',
    'Complete Collection': 'Complete Collection',
    'For those who want the whole collection.': 'Per chi vuole tutta la collezione.',
    '150 wallpapers': '150 sfondi',
    'You get every Essential artwork plus all the other versions and formats we made.':
        'Hai tutte le opere della Essential, più tutte le altre versioni e i formati che abbiamo creato.',
    '150 wallpapers in 4K': '150 sfondi in 4K',
    'Original versions + exclusive variations': 'Versioni originali + varianti esclusive',
    'Phone and laptop': 'Smartphone e computer',
    'Lock screen': 'Schermata di blocco',
    'Guide to change your wallpaper automatically': 'Guida per cambiare sfondo in automatico',
    'Weekly updates': 'Aggiornamenti ogni settimana',
    '30-day guarantee': 'Garanzia di 30 giorni',
    'That is less than 14 cents per wallpaper.': 'Sono meno di 14 centesimi a sfondo.',
    'That is less than 9 cents per wallpaper.': 'Sono meno di 9 centesimi a sfondo.',
    'GET THE COMPLETE COLLECTION': 'PRENDO LA COMPLETE COLLECTION',
    'Secure checkout · instant access': 'Pagamento sicuro · accesso immediato',
    'If you download it and it is not what you expected, just ask for a refund within the guarantee period.':
        'Se la scarichi e non è quello che ti aspettavi, basta chiedere il rimborso entro il periodo di garanzia.',
    'Before you continue...': 'Prima di continuare...',
    'You picked the 7,90 € collection.': 'Hai scelto la collezione da 7,90 €.',
    'But for just 5 € more, you can take the': 'Ma con soli 5 € in più puoi prendere la',
    'Complete': 'Complete',
    'On top of the 75 artworks, you get:': 'Oltre alle 75 opere, ricevi:',
    '150 wallpapers in total': '150 sfondi in totale',
    'Extra versions of the paintings': 'Versioni in più di ogni dipinto',
    'Lock screens': 'Schermate di blocco',
    'Auto-change guide': 'Guida al cambio automatico',
    'Today, 11,90 €': 'Oggi, 11,90 €',
    'Only 5 € more than the collection you picked.': 'Solo 5 € in più rispetto alla collezione che hai scelto.',
    'YES, I WANT THE COMPLETE': 'SÌ, VOGLIO LA COMPLETE',
    'no thanks, I will stick with the Essential': 'no grazie, resto sulla Essential',
    'Still': 'Hai ancora',
    'unsure?': 'dubbi?',
    'How do I get the wallpapers?': 'Come ricevo gli sfondi?',
    'Instantly. As soon as your payment is approved, you get access to download everything straight to your device. No waiting and no shipping.':
        'Subito. Appena il pagamento è approvato, puoi scaricare tutto direttamente sul tuo dispositivo. Niente attese e niente spedizioni.',
    'Does it work on my phone and computer?': 'Funziona sul mio smartphone e sul mio computer?',
    'Yes. Every wallpaper comes in a vertical version for phones (iPhone and Android) and a horizontal 4K version for Mac, Windows and laptops.':
        'Sì. Ogni sfondo ha una versione verticale per smartphone (iPhone e Android) e una orizzontale in 4K per Mac, Windows e portatili.',
    'Is it a one-time payment or a subscription?': 'È un pagamento unico o un abbonamento?',
    'A one-time payment. You pay once and get lifetime access, with no subscription and no recurring charges.':
        'Un pagamento unico. Paghi una volta e hai accesso a vita, senza abbonamento e senza addebiti ricorrenti.',
    'What is the difference between the Essential and the Complete Collection?':
        'Che differenza c’è tra la Essential e la Complete Collection?',
    'The Essential has 75 wallpapers in 4K. The Complete has twice as many (150), with every painting also in a Gold version, plus ultrawide, iPad and lock screen formats, bonuses and an extended guarantee.':
        'La Essential ha 75 sfondi in 4K. La Complete ne ha il doppio (150), con ogni dipinto anche in versione Gold, più i formati ultrawide, iPad e schermata di blocco, dei bonus e una garanzia più lunga.',
    'What if I do not like it?': 'E se non mi piace?',
    'You are covered by our guarantee. If you are not happy for any reason, just ask for a refund within the guarantee period and we will give you 100% of your money back. All the risk is on us.':
        'Ti copre la nostra garanzia. Se per qualsiasi motivo non ti convince, chiedi il rimborso entro il periodo di garanzia e ti restituiamo il 100% di quanto hai pagato. Il rischio è tutto nostro.',
    '© 2026 VESPRO. All rights reserved.': '© 2026 VESPRO. Tutti i diritti riservati.',
    'Privacy': 'Privacy',
    'Terms': 'Termini',
    'Contact': 'Contatti',
    '75 wallpapers in 4K': '75 sfondi in 4K',
    'from 7,90 €': 'da 7,90 €',
    'GET THE COLLECTION': 'VOGLIO LA COLLEZIONE',
    # Movies
    'VESPRO Movies™': 'VESPRO Movies™',
    'For those who just want the movie artworks.': 'Per chi vuole solo le opere di cinema.',
    'GET VESPRO MOVIES': 'PRENDO VESPRO MOVIES',
    '+ VESPRO Signature Collection™': '+ VESPRO Signature Collection™',
    'For those who want the movie artworks and the whole VESPRO™ collection.':
        'Per chi vuole le opere di cinema e tutta la collezione VESPRO™.',
    '80+ movie artworks + 150 wallpapers': 'Più di 80 opere di cinema + 150 sfondi',
    'You get VESPRO Movies™ plus the 150 wallpapers of the VESPRO Signature Collection™, with every version and format.':
        'Hai VESPRO Movies™ più i 150 sfondi della VESPRO Signature Collection™, con tutte le versioni e i formati.',
    'VESPRO Movies™ + VESPRO Signature Collection™ (150 wallpapers) in 4K':
        'VESPRO Movies™ + VESPRO Signature Collection™ (150 sfondi) in 4K',
    'GET MOVIES + SIGNATURE': 'PRENDO MOVIES + SIGNATURE',
    'But for just 5 € more, you also get the': 'Ma con soli 5 € in più hai anche la',
    'Signature Collection': 'Signature Collection',
    'On top of the movie artworks, you get:': 'Oltre alle opere di cinema, ricevi:',
    '150 wallpapers from the VESPRO Signature Collection™': '150 sfondi della VESPRO Signature Collection™',
    'YES, I WANT MOVIES + SIGNATURE': 'SÌ, VOGLIO MOVIES + SIGNATURE',
    'no thanks, just VESPRO Movies™': 'no grazie, solo VESPRO Movies™',
    'What is the difference between VESPRO Movies™ alone and with the VESPRO Signature Collection™?':
        'Che differenza c’è tra VESPRO Movies™ da solo e con la VESPRO Signature Collection™?',
    'VESPRO Movies™ has 80+ movie artworks in 4K. With the VESPRO Signature Collection™, you get those artworks plus 150 wallpapers, with a Gold version, ultrawide, iPad and lock screen formats, bonuses and an extended guarantee.':
        'VESPRO Movies™ ha più di 80 opere di cinema in 4K. Con la VESPRO Signature Collection™ hai quelle opere più 150 sfondi, con la versione Gold, i formati ultrawide, iPad e schermata di blocco, dei bonus e una garanzia più lunga.',
    '80+ movie wallpapers': 'Più di 80 sfondi di film',

    # ===== upsell Complete Archive =====
    'VESPRO™ Complete Archive | only on this page': 'VESPRO™ Complete Archive | solo su questa pagina',
    'Hold on, your wallpapers are already on their way. Read this page, because it self-destructs once you':
        'Aspetta, i tuoi sfondi sono già in arrivo. Leggi questa pagina, perché si autodistrugge appena',
    'leave': 'esci',
    'Thank you for': 'Grazie per aver',
    'trusting': 'creduto',
    'us': 'in noi',
    'If you bought, it is because you trusted VESPRO™ and loved the art. That means a lot to us.':
        'Se hai comprato, è perché ti fidi di VESPRO™ e perché queste opere ti sono piaciute. Per noi conta molto.',
    '500+ customers': 'Più di 500 clienti',
    'have already bought from us, and now you are part of this community. Welcome!':
        'hanno già comprato da noi, e adesso fai parte anche tu di questa community. Ti diamo il benvenuto!',
    'Wait, there is': 'Aspetta, c’è',
    'one more thing': 'ancora una cosa',
    'Your collection from today': 'La tua collezione di oggi',
    'becomes free': 'diventa gratis',
    'With the Complete Archive you get': 'Con il Complete Archive hai',
    'every VESPRO™ collection': 'tutte le collezioni VESPRO™',
    ', the exclusives nobody else has and': ', le esclusive che nessun altro ha e',
    'VIP access to every collection still to come': 'l’accesso VIP a tutte le collezioni in arrivo',
    '. And what you paid today for the': '. E quello che hai pagato oggi per la tua',
    'becomes a discount.': 'diventa uno sconto.',
    'Already paid': 'Già pagato',
    'Left to pay': 'Resta da pagare',
    'Full Complete Archive:': 'Complete Archive intero:',
    'Complete Archive': 'Complete Archive',
    'You already paid': 'Hai già pagato',
    'You pay now': 'Paghi adesso',
    'You got one collection. For': 'Hai preso una collezione. Con',
    ', you get': ' le hai',
    'all of them': 'tutte',
    ': the ones already out, the next ones and the art that never even shows up on the site.':
        ': quelle già uscite, le prossime e le opere che sul sito non compaiono nemmeno.',
    'VIP Access': 'Accesso VIP',
    # coleção nova de 05/01/2027 e VESPRO Digital Club (20/12/2026)
    'New collection on January 5:': 'Nuova collezione il 5 gennaio:',
    'added to your members area as soon as it drops.': 'si aggiunge alla tua area membri appena esce.',
    'VESPRO Digital Club:': 'VESPRO Digital Club:',
    'our exclusive community, opening now.': 'la nostra community esclusiva, che apre adesso.',
    'Coming soon:': 'In arrivo:',
    'Digital Club': 'Digital Club',
    'VESPRO Digital Club': 'VESPRO Digital Club',
    'We are opening an exclusive VESPRO™ community': 'Stiamo aprendo una community esclusiva VESPRO™',
    ', and a new collection arrives on January 5': ', e il 5 gennaio arriva una nuova collezione',
    '. This is still the pre-launch: get VIP Access now and you already lock in': '. Siamo ancora in prelancio: prendi adesso l’accesso VIP e ti assicuri già',
    'both': 'entrambe le cose',
    'your spot in the Club': 'il tuo posto nel Club',
    'Come on, you are not going to let this one slip away, are you?': 'Dai, questa non te la lascerai mica scappare, vero?',
    'If you are a founder, or want to build good connections with ambitious young people and entrepreneurs, and even promote your own service with our approval, the Club is for you.':
        'Se hai fondato un tuo progetto, o se vuoi creare buoni contatti con giovani ambiziosi e imprenditori, e anche promuovere il tuo servizio con la nostra approvazione, il Club fa per te.',
    'Every collection already released': 'Tutte le collezioni già uscite',
    ', in one place.': ', in un unico posto.',
    'Collections nobody else has:': 'Collezioni che nessun altro ha:',
    '200+ artworks that are not sold on the site or anywhere else.': 'più di 200 opere che non sono in vendita né sul sito né altrove.',
    'Every upcoming collection': 'Ogni nuova collezione',
    'lands in your members area when it comes out, at no extra cost. You get it before anyone else.':
        'arriva nella tua area membri appena esce, senza costi in più. La ricevi prima di tutti.',
    'I WANT IT ALL + VIP ACCESS': 'VOGLIO TUTTO + L’ACCESSO VIP',
    'FOR': 'A',
    'Just a sample. The rest you only see inside.': 'È solo un assaggio. Il resto lo vedi soltanto dentro.',
    'See the difference:': 'Guarda la differenza:',
    'Bought the Essential': 'Hai preso la Essential',
    'Bought the Complete': 'Hai preso la Complete',
    'You, with the Complete Archive': 'Tu, con il Complete Archive',
    'Wallpapers': 'Sfondi',
    'your collection + 200+ exclusives': 'la tua collezione + oltre 200 esclusive',
    'Collections already released': 'Collezioni già uscite',
    'only the one you chose': 'solo quella scelta',
    'Exclusive collections (nobody else has them)': 'Collezioni esclusive (nessun altro le ha)',
    'VIP access to upcoming collections': 'Accesso VIP alle prossime collezioni',
    'pay again': 'paghi di nuovo',
    'added to your members area, free': 'nella tua area membri, gratis',
    'Pay once,': 'Paghi una volta,',
    'almost nothing': 'quasi niente',
    ', and never buy another collection again.': ', e non compri mai più un’altra collezione.',
    'On the screens of people': 'Sugli schermi di chi',
    'who have it': 'ce\u00a0l’ha\u00a0già',
    'Only on this page': 'Solo su questa pagina',
    'Every collection, the exclusives and VIP access to everything still to come.':
        'Tutte le collezioni, le esclusive e l’accesso VIP a tutto quello che deve ancora uscire.',
    'All of VESPRO™, forever': 'Tutto VESPRO™, per sempre',
    'You keep your collection, every other one already released, the exclusives and each new collection that comes out from now on.':
        'Tieni la tua collezione, tutte le altre già uscite, le esclusive e ogni nuova collezione che uscirà da adesso in poi.',
    'VIP Access:': 'Accesso VIP:',
    'every future collection, without paying again': 'tutte le collezioni future, senza pagare di nuovo',
    'Exclusive collections nobody else has (200+ artworks)': 'Collezioni esclusive che nessun altro ha (più di 200 opere)',
    'Art that never shows up on the site': 'Opere che sul sito non compaiono mai',
    'Phone, laptop, iPad and ultrawide': 'Smartphone, computer, iPad e ultrawide',
    'Archive': 'Archive',
    '€ you already paid': '€ già pagati',
    'Each new collection costs': 'Ogni nuova collezione costa',
    '. With VIP access, you': '. Con l’accesso VIP',
    'never pay for another one': 'non ne paghi più nessuna',
    'Was': 'Prima',
    'Less than 18 cents per wallpaper.': 'Meno di 18 centesimi a sfondo.',
    'Less than a lunch, for everything VESPRO™ has made and will make. What you paid today is already taken off.':
        'Meno di una cena fuori, per tutto quello che VESPRO™ ha fatto e farà. Quello che hai pagato oggi è già scalato.',
    'No thanks, I will keep just my collection': 'No grazie, tengo solo la mia collezione',
    'Secure purchase · instant access': 'Acquisto sicuro · accesso immediato',
    'Zero risk:': 'Zero rischi:',
    '7-day guarantee. Not for you? We refund everything.': 'garanzia di 7 giorni. Non fa per te? Ti rimborsiamo tutto.',
    'How can it be this cheap?': 'Come fa a costare così poco?',
    'You are already a customer. We do not need to pay for ads to find you again, and that saving becomes your discount. This price only shows up now, on this page.':
        'Sei già cliente. Non dobbiamo pagare pubblicità per ritrovarti, e quel risparmio diventa il tuo sconto. Questo prezzo compare solo adesso, su questa pagina.',
    '7-day guarantee. If you download it and it is not what you expected, just ask for a refund.':
        'Garanzia di 7 giorni. Se lo scarichi e non è quello che ti aspettavi, basta chiedere il rimborso.',
    'VESPRO™ · all rights reserved': 'VESPRO™ · tutti i diritti riservati',

    # ===== upsell: copy nova de 10/12/2026 (compra aprovada e entregue, aviso para não sair da página) =====
    '✓ Payment approved. Your': '✓ Pagamento approvato. La tua',
    'has already been sent to your email.': 'è già stata inviata alla tua email.',
    'Don&#39;t close this page yet:': 'Non chiudere ancora questa pagina:',
    'this customer price is a one-time offer. If you leave, the Archive goes back to its regular price and this offer will not come back.':
        'questo prezzo per i clienti è un’offerta unica. Se esci, l’Archive torna al prezzo normale e questa offerta non si ripete.',
    'Your purchase is': 'Il tuo acquisto è',
    'confirmed': 'confermato',
    'You do not need to do anything else: your collection is already on its way to your email. If you bought, it is because you trusted VESPRO™ and loved the art. That means a lot to us.':
        'Non devi fare altro: la tua collezione è già in viaggio verso la tua email. Se hai comprato, è perché ti fidi di VESPRO™ e perché queste opere ti sono piaciute. Per noi conta molto.',
    'An invitation for customers only · optional': 'Un invito solo per i clienti · facoltativo',
    'Want': 'Vuoi',
    'every': 'tutte',
    'VESPRO™ collection?': 'le collezioni VESPRO™?',
    '. Since you just bought, you get the customer price.': '. Visto che hai appena comprato, hai il prezzo per i clienti.',
    'Customer price': 'Prezzo per i clienti',
    'One-time, separate payment. Your': 'Pagamento unico e separato. La tua',
    'is already paid for and yours, whether you accept or not.': 'è già pagata ed è tua, che tu accetti o no.',
    'YES, I WANT EVERY COLLECTION': 'SÌ, VOGLIO TUTTE LE COLLEZIONI',
    'Regular price': 'Prezzo normale',
    '· for you, as a customer:': '· per te, che sei cliente:',
    'Less than a lunch, for everything VESPRO™ has made and will make.': 'Meno di una cena fuori, per tutto quello che VESPRO™ ha fatto e farà.',
    'No thanks, I will keep just my collection (it has already been sent)': 'No grazie, tengo solo la mia collezione (è già stata inviata)',
    'Do I need to buy this to get my collection?': 'Devo comprare questo per ricevere la mia collezione?',
    'No. Your collection is already paid for and sent to your email. The Archive is an extra, only for those who want it all.':
        'No. La tua collezione è già pagata e inviata alla tua email. L’Archive è un extra, solo per chi vuole tutto.',
    'You are already a customer. We do not need to pay for ads to find you again, and that saving becomes your discount. This customer price is only valid on this page: after that the Archive goes back to its regular price and this offer will not come back.':
        'Sei già cliente. Non dobbiamo pagare pubblicità per ritrovarti, e quel risparmio diventa il tuo sconto. Questo prezzo per i clienti vale solo su questa pagina: dopo, l’Archive torna al prezzo normale e questa offerta non si ripete.',

    # ===== downsell Collections + 200 Exclusives =====
    'VESPRO™ Collections + 200 exclusives | only on this page': 'Collezioni VESPRO™ + 200 esclusive | solo su questa pagina',
    'Hold on. Before you go, there is one last offer that only shows up': 'Aspetta. Prima di andare, c’è un’ultima offerta che compare solo',
    'here': 'qui',
    'Fine, the VIP': 'Va bene, il VIP',
    'can wait': 'può aspettare',
    'We get it. But here is the thing: you can still take the collections missing from your order and the 200+ paintings we never show in our ads, for much less.':
        'Lo capiamo. Però puoi ancora prendere le collezioni che mancano al tuo ordine e gli oltre 200 dipinti che non mostriamo mai nelle nostre pubblicità, a molto meno.',
    'Done, your purchase is confirmed!': 'Fatto, il tuo acquisto è confermato!',
    'Your collection is ready in the members area:': 'La tua collezione ti aspetta nell’area membri:',
    '(log in with the email you used).': '(entra con l’email che hai usato per l’acquisto).',
    'The ones you are missing +': 'Quelle che ti mancano +',
    '200 exclusives': '200 esclusive',
    'You get everything VESPRO™ has released that is not yours yet. The only thing left out is the collections still to come: those belong to VIP Access.':
        'Ricevi tutto quello che VESPRO™ ha pubblicato e che non hai ancora. Restano fuori solo le collezioni in arrivo: quelle fanno parte dell’accesso VIP.',
    'What you get': 'Cosa ricevi',
    'Signature Collection:': 'Signature Collection:',
    '150 oil paintings, the main collection.': '150 dipinti a olio, la collezione principale.',
    'Shadows:': 'Shadows:',
    'the black and white side of VESPRO™.': 'il lato in bianco e nero di VESPRO™.',
    'Sporting:': 'Sporting:',
    'cars, speed and sport.': 'auto, velocità e sport.',
    'VESPRO Movies:': 'VESPRO Movies:',
    '80 scenes from films and series.': '80 scene di film e serie.',
    '200+ exclusives:': 'Più di 200 esclusive:',
    'the paintings that never show up on the site or in our ads.': 'i dipinti che non compaiono mai sul sito né nelle nostre pubblicità.',
    'GET THE COLLECTIONS': 'PRENDO LE COLLEZIONI',
    'The collections + 200 exclusives': 'Le collezioni + 200 esclusive',
    'Everything released so far, without VIP access to the next ones.': 'Tutto quello che è uscito finora, senza l’accesso VIP alle prossime.',
    'More than 600 oil paintings, all at once': 'Più di 600 dipinti a olio, tutti insieme',
    'You keep your collection, plus every other one already released and the 200+ that stay off the site.':
        'Tieni la tua collezione, più tutte le altre già uscite e le oltre 200 opere che restano fuori dal sito.',
    'Signature Collection: 150 paintings': 'Signature Collection: 150 dipinti',
    'Shadows, in black and white': 'Shadows, in bianco e nero',
    'Sporting, sport and speed': 'Sporting, sport e velocità',
    'VESPRO Movies: 80 scenes from films and series': 'VESPRO Movies: 80 scene di film e serie',
    '200+ exclusives that never show up on the site': 'Più di 200 esclusive che sul sito non compaiono mai',
    'Phone and laptop, all in one place: your members area': 'Smartphone e computer, tutto in un unico posto: la tua area membri',
    'Bought separately, these collections cost': 'Comprate separatamente, queste collezioni costano',
    'Pay once. No subscription, no monthly fee.': 'Paghi una volta. Niente abbonamento, niente canone mensile.',
    'GET THE COLLECTIONS + 200 EXCLUSIVES': 'PRENDO LE COLLEZIONI + 200 ESCLUSIVE',
    'Why is it cheaper than the VIP?': 'Perché costa meno del VIP?',
    'Because the collections still to come are not included here. And if you know us, you know we do not do fake scarcity. This price only shows up now, after your purchase.':
        'Perché qui non sono incluse le collezioni in arrivo. E se ci conosci, sai che da noi la finta scarsità non esiste. Questo prezzo compare solo adesso, dopo il tuo acquisto.',
}

ATRIBUTOS = {
    'Customer price': 'Prezzo per i clienti',
    'Exclusive wallpapers painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        'Sfondi esclusivi dipinti a olio con tecnica a impasto per il tuo computer e il tuo smartphone. 4K, download immediato, pagamento unico.',
    'Turn your screen into a painting | VESPRO': 'Trasforma il tuo schermo in un dipinto | VESPRO',
    '75 wallpapers painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        '75 sfondi dipinti a olio con tecnica a impasto per il tuo computer e il tuo smartphone. 4K, download immediato, pagamento unico.',
    'Wallpapers inspired by cinema, painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        'Sfondi ispirati al cinema, dipinti a olio con tecnica a impasto per il tuo computer e il tuo smartphone. 4K, download immediato, pagamento unico.',
    '80+ movie scenes painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        'Più di 80 scene di film dipinte a olio con tecnica a impasto per il tuo computer e il tuo smartphone. 4K, download immediato, pagamento unico.',
    'Impasto wallpaper preview for laptop': 'Anteprima dello sfondo dipinto a olio per computer',
    'Impasto wallpaper preview for phone': 'Anteprima dello sfondo dipinto a olio per smartphone',
    'Monitor and laptop with the default wallpaper': 'Monitor e portatile con lo sfondo predefinito',
    'The same monitor and laptop with a VESPRO impasto oil painting': 'Lo stesso monitor e lo stesso portatile con un dipinto a olio VESPRO',
    'Customer with Vespro wallpapers on three monitors': 'Cliente con sfondi Vespro su tre monitor',
    'Customer with a Vespro wallpaper on a laptop on the desk': 'Cliente con uno sfondo Vespro sul portatile, sulla scrivania',
    'Customer with the cat wallpaper on two monitors': 'Cliente con lo sfondo del gatto su due monitor',
    'Customer with a Vespro wallpaper on a two monitor setup': 'Cliente con uno sfondo Vespro su un setup a due monitor',
    'Customer with a black and white Vespro wallpaper on a laptop': 'Cliente con uno sfondo Vespro in bianco e nero sul portatile',
    'Customer with a Vespro wallpaper on a laptop desktop': 'Cliente con uno sfondo Vespro sul desktop del portatile',
    'Customer with a Vespro wallpaper on a tablet': 'Cliente con uno sfondo Vespro su un tablet',
    'WhatsApp conversation: a customer shares a photo of their laptop with the wallpaper and says they love it':
        'Conversazione WhatsApp: un cliente manda una foto del suo portatile con lo sfondo e dice che lo adora',
    'Instagram conversation: a customer bought all the collections and shows a slideshow that switches every 30 minutes':
        'Conversazione Instagram: un cliente ha comprato tutte le collezioni e mostra uno slideshow che cambia ogni 30 minuti',
    'Instagram conversation: a customer shares a video of their new wallpaper and says it looks amazing':
        'Conversazione Instagram: un cliente manda un video del suo nuovo sfondo e dice che è bellissimo',
    'Instagram conversation: a customer shares a multi-monitor setup and says the result is insane':
        'Conversazione Instagram: un cliente mostra il suo setup con più monitor e dice che il risultato è pazzesco',
    'WhatsApp conversation: a customer says their PC looks much better and praises the wallpapers':
        'Conversazione WhatsApp: un cliente dice che il suo PC è molto più bello e fa i complimenti agli sfondi',
    'Instagram conversation: a customer bought today and shares the wallpaper on a laptop':
        'Conversazione Instagram: un cliente ha comprato oggi e mostra lo sfondo sul portatile',
    'Instagram conversation: a customer shares their setup and calls it the best wallpaper ever':
        'Conversazione Instagram: un cliente mostra il suo setup e lo definisce lo sfondo più bello di sempre',
    'Close': 'Chiudi',
    'VESPRO, back to top': 'VESPRO, torna all’inizio',
    'VESPRO Complete Archive': 'VESPRO Complete Archive',
    'How the discount works': 'Come funziona lo sconto',
    'Some artworks from the Complete Archive': 'Alcune opere del Complete Archive',
    'Customer setup photos': 'Foto dei setup dei clienti',
    'Customer with VESPRO wallpapers on three monitors': 'Cliente con sfondi VESPRO su tre monitor',
    'Customer with a VESPRO wallpaper on a two monitor setup': 'Cliente con uno sfondo VESPRO su un setup a due monitor',
    'VESPRO collections + 200 exclusives': 'Collezioni VESPRO + 200 esclusive',
    'Some artworks from the collections': 'Alcune opere delle collezioni',
}

# textos que ficam iguais (marca, nomes de aparelho, endereço)
MANTER = {'VESPRO', 'iPad', 'members.vesprowallpapers.com', 'Ultrawide 21:9', 'Ultrawide', '#060a10'}
