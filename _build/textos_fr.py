# Tradução das páginas dos EUA para o francês da França (fr-FR). Tratamento "vous", sem travessões.
# Chave = texto da página dos EUA como aparece entre as tags (espaços juntados), já com o preço em euro e com os preços da
# Alemanha (PRECOS do gerar_fr.py, ex.: 7,90 €). Mesmas chaves do textos_es.py.
# Nomes de produto ficam em inglês (Essential Collection, Complete Collection, Complete Archive, Signature Collection,
# Shadows, Sporting, VESPRO Movies™), iguais aos da KashPay e da área de membros.
# Espaço antes de ? ! : ; e dentro das aspas « » : escreva espaço normal; o gerar_fr.py troca por espaço inseparável.
# Headline: "Transforme sua tela em uma pintura" = "Transformez votre écran en une peinture" (tradução fiel, não mudar).

# parágrafos da frase que acende palavra por palavra ('|' = quebra de linha)
FRASE_ANIMADA = [
    'L’idée n’a jamais été de faire « un fond d’écran de plus ».',
    'Chaque pièce doit avoir l’air d’une vraie peinture : coups de pinceau épais, texture, ombre, lumière et énormément de profondeur.',
    'Le genre d’image qui vous fait regarder deux fois, parce qu’on dirait qu’il y a un tableau dans votre écran.',
    'Et puisqu’on passe presque toute la journée devant l’ordinateur et le téléphone...|autant que ce soit beau.',
]

TEXTOS = {
    # ===== página principal (index) e Movies =====
    'VESPRO | 75 Oil Painting Wallpapers': 'VESPRO | 75 fonds d’écran en peinture à l’huile',
    'VESPRO | Movie Wallpapers in Oil Painting': 'VESPRO | Fonds d’écran cinéma en peinture à l’huile',
    'Turn your screen into a': 'Transformez votre écran en une',
    'painting': 'peinture',
    '75 wallpapers painted in impasto oil, made to look truly beautiful on your laptop and phone.':
        '75 fonds d’écran peints à l’huile en impasto, pensés pour être vraiment beaux sur votre ordinateur et votre smartphone.',
    'Texture, brushstrokes and colors that make your screen feel brand new.':
        'De la matière, des coups de pinceau et des couleurs qui donnent à votre écran un air tout neuf.',
    '80+ scenes from films and series that defined an era, painted in impasto oil for your laptop and phone.':
        'Plus de 80 scènes de films et de séries qui ont marqué une époque, peintes à l’huile en impasto pour votre ordinateur et votre smartphone.',
    'Texture, brushstrokes and that cinematic light that makes your screen feel brand new.':
        'De la matière, des coups de pinceau et cette lumière de cinéma qui donne à votre écran un air tout neuf.',
    'GET THE COLLECTION FOR 7,90 €': 'JE VEUX LA COLLECTION À 7,90 €',
    'Instant download · Mac, Windows, iPhone and Android · one-time payment':
        'Téléchargement immédiat · Mac, Windows, iPhone et Android · paiement unique',
    'A few of our': 'Quelques-uns de nos',
    'favorites': 'favoris',
    'Here is a taste of what is inside the collection.': 'Un avant-goût de ce que contient la collection.',
    'On the site they are compressed. When you download, you get everything at full resolution.':
        'Sur le site, ils sont compressés. Au téléchargement, vous recevez tout en pleine résolution.',
    'Laptop': 'Ordinateur',
    'Phone': 'Smartphone',
    'And these are just a few.': 'Et ce n’est qu’un aperçu.',
    '75 paintings in the Essential and 150 in the Complete.': '75 peintures dans l’Essential et 150 dans la Complete.',
    '80+ movie artworks in VESPRO Movies™, plus 150 wallpapers in the VESPRO Signature Collection™.':
        'Plus de 80 œuvres de cinéma dans VESPRO Movies™, et en plus 150 fonds d’écran dans la VESPRO Signature Collection™.',
    'I WANT TO SEE THEM ALL': 'JE VEUX TOUT VOIR',
    'It changes more than you': 'Ça change plus que vous ne le',
    'think.': 'pensez.',
    'Drag to the side and compare.': 'Faites glisser sur le côté et comparez.',
    'On one side, a regular wallpaper.': 'D’un côté, un fond d’écran ordinaire.',
    'On the other, one of the paintings from the collection.': 'De l’autre, une des peintures de la collection.',
    'Before': 'Avant',
    'After': 'Après',
    'I WANT MY SCREEN TO LOOK LIKE THIS': 'JE VEUX MON ÉCRAN COMME ÇA',
    'What is in the': 'Ce que contient la',
    'collection': 'collection',
    '75 artworks': '75 œuvres',
    'Paintings in different styles and compositions, all with the impasto oil look.':
        'Des peintures de styles et de compositions différents, toutes avec le rendu de l’huile en impasto.',
    'Darker, lighter, classic, abstract and plenty that look incredible on a big screen.':
        'Plus sombres, plus claires, classiques, abstraites, et beaucoup qui sont incroyables sur un grand écran.',
    '80+ movie artworks': 'Plus de 80 œuvres de cinéma',
    'Scenes from films and series that defined an era, all repainted in impasto oil.':
        'Des scènes de films et de séries qui ont marqué une époque, toutes repeintes à l’huile en impasto.',
    'Mafia, casinos, the perfect heist, a hero in the city at night and plenty that look incredible on a big screen.':
        'Mafia, casinos, le casse parfait, un héros dans la ville la nuit, et beaucoup qui sont incroyables sur un grand écran.',
    'All in 4K': 'Tout en 4K',
    'The laptop versions come in 3840 × 2160.': 'Les versions pour ordinateur sont en 3840 × 2160.',
    'Sharp on a MacBook, a Windows laptop or a monitor.': 'Nettes sur un MacBook, un PC portable Windows ou un écran externe.',
    'Phone versions included': 'Versions smartphone incluses',
    'The same artworks, adapted for a vertical screen.': 'Les mêmes œuvres, adaptées à l’écran vertical.',
    'Not just the image cut down the middle.': 'Pas juste l’image coupée en deux.',
    'Download and go': 'Téléchargez, c’est prêt',
    'As soon as your payment is approved, you get access.': 'Dès que votre paiement est validé, vous avez accès à tout.',
    'Files are sorted by format, so your folders never turn into a mess.':
        'Les fichiers sont classés par format, pour que vos dossiers ne deviennent jamais un fouillis.',
    'The Vespro': 'La',
    'community': 'communauté Vespro',
    'People who have already upgraded their screens and sent us a photo.':
        'Des gens qui ont déjà changé leur écran et nous ont envoyé une photo.',
    'Send yours and it goes up on the wall.': 'Envoyez la vôtre et elle rejoint le mur.',
    'Customer photo': 'Photo client',
    'Took a photo of your screen? Send it to us on WhatsApp and we will add it to the wall.':
        'Vous avez pris votre écran en photo ? Envoyez-la-nous sur WhatsApp et on l’ajoute au mur.',
    'I WANT MINE': 'JE VEUX LA MIENNE',
    'Choose your': 'Choisissez votre',
    'It is a one-time payment.': 'C’est un paiement unique.',
    'No subscription, no monthly fee and no recurring charges.': 'Sans abonnement, sans mensualité et sans prélèvement récurrent.',
    'Essential Collection': 'Essential Collection',
    'For those who just want the art, simple as that.': 'Pour ceux qui veulent juste l’art, tout simplement.',
    'One-time payment': 'Paiement unique',
    '75 wallpapers': '75 fonds d’écran',
    '4K laptop version': 'Version 4K pour ordinateur',
    'Phone version': 'Version smartphone',
    'Mac, Windows, iPhone and Android': 'Mac, Windows, iPhone et Android',
    'Instant download': 'Téléchargement immédiat',
    'Lifetime access': 'Accès à vie',
    '7-day guarantee': 'Garantie de 7 jours',
    'GET THE ESSENTIAL': 'JE PRENDS L’ESSENTIAL',
    'Most popular': 'La plus choisie',
    'Complete Collection': 'Complete Collection',
    'For those who want the whole collection.': 'Pour ceux qui veulent toute la collection.',
    '150 wallpapers': '150 fonds d’écran',
    'You get every Essential artwork plus all the other versions and formats we made.':
        'Vous avez toutes les œuvres de l’Essential, plus toutes les autres versions et tous les formats que nous avons créés.',
    '150 wallpapers in 4K': '150 fonds d’écran en 4K',
    'Original versions + exclusive variations': 'Versions originales + variantes exclusives',
    'Phone and laptop': 'Smartphone et ordinateur',
    'Lock screen': 'Écran de verrouillage',
    'Guide to change your wallpaper automatically': 'Guide pour changer de fond d’écran automatiquement',
    'Weekly updates': 'Mises à jour chaque semaine',
    '30-day guarantee': 'Garantie de 30 jours',
    'That is less than 14 cents per wallpaper.': 'Soit moins de 14 centimes par fond d’écran.',
    'That is less than 9 cents per wallpaper.': 'Soit moins de 9 centimes par fond d’écran.',
    'GET THE COMPLETE COLLECTION': 'JE PRENDS LA COMPLETE COLLECTION',
    'Secure checkout · instant access': 'Paiement sécurisé · accès immédiat',
    'If you download it and it is not what you expected, just ask for a refund within the guarantee period.':
        'Si vous la téléchargez et que ce n’est pas ce que vous attendiez, il suffit de demander le remboursement pendant la période de garantie.',
    'Before you continue...': 'Avant de continuer...',
    'You picked the 7,90 € collection.': 'Vous avez choisi la collection à 7,90 €.',
    'But for just 5 € more, you can take the': 'Mais pour seulement 5 € de plus, vous pouvez prendre la',
    'Complete': 'Complete',
    'On top of the 75 artworks, you get:': 'En plus des 75 œuvres, vous recevez :',
    '150 wallpapers in total': '150 fonds d’écran au total',
    'Extra versions of the paintings': 'Des versions en plus de chaque peinture',
    'Lock screens': 'Écrans de verrouillage',
    'Auto-change guide': 'Guide du changement automatique',
    'Today, 11,90 €': 'Aujourd’hui, 11,90 €',
    'Only 5 € more than the collection you picked.': 'Seulement 5 € de plus que la collection choisie.',
    'YES, I WANT THE COMPLETE': 'OUI, JE VEUX LA COMPLETE',
    'no thanks, I will stick with the Essential': 'non merci, je garde l’Essential',
    'Still': 'Encore des',
    'unsure?': 'doutes ?',
    'How do I get the wallpapers?': 'Comment je reçois les fonds d’écran ?',
    'Instantly. As soon as your payment is approved, you get access to download everything straight to your device. No waiting and no shipping.':
        'Tout de suite. Dès que votre paiement est validé, vous pouvez tout télécharger directement sur votre appareil. Pas d’attente, pas de livraison.',
    'Does it work on my phone and computer?': 'Ça marche sur mon smartphone et mon ordinateur ?',
    'Yes. Every wallpaper comes in a vertical version for phones (iPhone and Android) and a horizontal 4K version for Mac, Windows and laptops.':
        'Oui. Chaque fond d’écran existe en version verticale pour smartphone (iPhone et Android) et en version horizontale 4K pour Mac, Windows et ordinateurs portables.',
    'Is it a one-time payment or a subscription?': 'C’est un paiement unique ou un abonnement ?',
    'A one-time payment. You pay once and get lifetime access, with no subscription and no recurring charges.':
        'Un paiement unique. Vous payez une fois et vous avez un accès à vie, sans abonnement et sans prélèvement récurrent.',
    'What is the difference between the Essential and the Complete Collection?':
        'Quelle différence entre l’Essential et la Complete Collection ?',
    'The Essential has 75 wallpapers in 4K. The Complete has twice as many (150), with every painting also in a Gold version, plus ultrawide, iPad and lock screen formats, bonuses and an extended guarantee.':
        'L’Essential contient 75 fonds d’écran en 4K. La Complete en a deux fois plus (150), avec chaque peinture aussi en version Gold, plus les formats ultrawide, iPad et écran de verrouillage, des bonus et une garantie plus longue.',
    'What if I do not like it?': 'Et si ça ne me plaît pas ?',
    'You are covered by our guarantee. If you are not happy for any reason, just ask for a refund within the guarantee period and we will give you 100% of your money back. All the risk is on us.':
        'Vous êtes couvert par notre garantie. Si, pour une raison ou une autre, vous n’êtes pas satisfait, demandez le remboursement pendant la période de garantie et on vous rend 100 % de votre argent. Tout le risque est pour nous.',
    '© 2026 VESPRO. All rights reserved.': '© 2026 VESPRO. Tous droits réservés.',
    'Privacy': 'Confidentialité',
    'Terms': 'Conditions',
    'Contact': 'Contact',
    '75 wallpapers in 4K': '75 fonds d’écran en 4K',
    'from 7,90 €': 'dès 7,90 €',
    'GET THE COLLECTION': 'JE VEUX LA COLLECTION',
    # Movies
    'VESPRO Movies™': 'VESPRO Movies™',
    'For those who just want the movie artworks.': 'Pour ceux qui veulent juste les œuvres de cinéma.',
    'GET VESPRO MOVIES': 'JE PRENDS VESPRO MOVIES',
    '+ VESPRO Signature Collection™': '+ VESPRO Signature Collection™',
    'For those who want the movie artworks and the whole VESPRO™ collection.':
        'Pour ceux qui veulent les œuvres de cinéma et toute la collection VESPRO™.',
    '80+ movie artworks + 150 wallpapers': 'Plus de 80 œuvres de cinéma + 150 fonds d’écran',
    'You get VESPRO Movies™ plus the 150 wallpapers of the VESPRO Signature Collection™, with every version and format.':
        'Vous avez VESPRO Movies™, plus les 150 fonds d’écran de la VESPRO Signature Collection™, avec toutes les versions et tous les formats.',
    'VESPRO Movies™ + VESPRO Signature Collection™ (150 wallpapers) in 4K':
        'VESPRO Movies™ + VESPRO Signature Collection™ (150 fonds d’écran) en 4K',
    'GET MOVIES + SIGNATURE': 'JE PRENDS MOVIES + SIGNATURE',
    'But for just 5 € more, you also get the': 'Mais pour seulement 5 € de plus, vous avez aussi la',
    'Signature Collection': 'Signature Collection',
    'On top of the movie artworks, you get:': 'En plus des œuvres de cinéma, vous recevez :',
    '150 wallpapers from the VESPRO Signature Collection™': '150 fonds d’écran de la VESPRO Signature Collection™',
    'YES, I WANT MOVIES + SIGNATURE': 'OUI, JE VEUX MOVIES + SIGNATURE',
    'no thanks, just VESPRO Movies™': 'non merci, juste VESPRO Movies™',
    'What is the difference between VESPRO Movies™ alone and with the VESPRO Signature Collection™?':
        'Quelle différence entre VESPRO Movies™ seul et avec la VESPRO Signature Collection™ ?',
    'VESPRO Movies™ has 80+ movie artworks in 4K. With the VESPRO Signature Collection™, you get those artworks plus 150 wallpapers, with a Gold version, ultrawide, iPad and lock screen formats, bonuses and an extended guarantee.':
        'VESPRO Movies™ contient plus de 80 œuvres de cinéma en 4K. Avec la VESPRO Signature Collection™, vous avez ces œuvres plus 150 fonds d’écran, avec une version Gold, les formats ultrawide, iPad et écran de verrouillage, des bonus et une garantie plus longue.',
    '80+ movie wallpapers': 'Plus de 80 fonds d’écran cinéma',

    # ===== upsell Complete Archive =====
    'VESPRO™ Complete Archive | only on this page': 'VESPRO™ Complete Archive | uniquement sur cette page',
    'Hold on, your wallpapers are already on their way. Read this page, because it self-destructs once you':
        'Attendez, vos fonds d’écran sont déjà en route. Lisez cette page, car elle s’autodétruit dès que vous',
    'leave': 'la quittez',
    'Thank you for': 'Merci de',
    'trusting': 'nous faire',
    'us': 'confiance',
    'If you bought, it is because you trusted VESPRO™ and loved the art. That means a lot to us.':
        'Si vous avez acheté, c’est que vous avez fait confiance à VESPRO™ et que l’art vous a plu. Ça compte beaucoup pour nous.',
    '500+ customers': 'Plus de 500 clients',
    'have already bought from us, and now you are part of this community. Welcome!':
        'ont déjà acheté chez nous, et maintenant vous faites partie de cette communauté. Bienvenue !',
    'Wait, there is': 'Attendez, il y a',
    'one more thing': 'encore une chose',
    'Your collection from today': 'Votre collection d’aujourd’hui',
    'becomes free': 'devient gratuite',
    'With the Complete Archive you get': 'Avec le Complete Archive, vous avez',
    'every VESPRO™ collection': 'toutes les collections VESPRO™',
    ', the exclusives nobody else has and': ', les exclusivités que personne d’autre n’a et',
    'VIP access to every collection still to come': 'l’accès VIP à toutes les collections à venir',
    '. And what you paid today for the': '. Et ce que vous avez payé aujourd’hui pour votre',
    'becomes a discount.': 'devient une réduction.',
    'Already paid': 'Déjà payé',
    'Left to pay': 'Reste à payer',
    'Full Complete Archive:': 'Complete Archive en entier :',
    'Complete Archive': 'Complete Archive',
    'You already paid': 'Vous avez déjà payé',
    'You pay now': 'Vous payez maintenant',
    'You got one collection. For': 'Vous avez pris une collection. Pour',
    ', you get': ', vous les avez',
    'all of them': 'toutes',
    ': the ones already out, the next ones and the art that never even shows up on the site.':
        ' : celles déjà sorties, les prochaines et l’art qui n’apparaît même pas sur le site.',
    'VIP Access': 'Accès VIP',
    # coleção nova de 05/01/2027 e VESPRO Digital Club (20/12/2026)
    'New collection on January 5:': 'Nouvelle collection le 5 janvier :',
    'added to your members area as soon as it drops.': 'ajoutée à votre espace membres dès sa sortie.',
    'VESPRO Digital Club:': 'VESPRO Digital Club :',
    'our exclusive community, opening now.': 'notre communauté exclusive, qui ouvre maintenant.',
    'Coming soon:': 'Bientôt :',
    'Digital Club': 'Digital Club',
    'VESPRO Digital Club': 'VESPRO Digital Club',
    'We are opening an exclusive VESPRO™ community': 'Nous ouvrons une communauté exclusive VESPRO™',
    ', and a new collection arrives on January 5': ', et une nouvelle collection arrive le 5 janvier',
    '. This is still the pre-launch: get VIP Access now and you already lock in': '. On est encore en prélancement : prenez l’accès VIP maintenant et vous vous assurez déjà',
    'both': 'les deux',
    'your spot in the Club': 'votre place dans le Club',
    'Come on, you are not going to let this one slip away, are you?': 'Allez, vous n’allez pas laisser passer ça, si ?',
    'If you are a founder, or want to build good connections with ambitious young people and entrepreneurs, and even promote your own service with our approval, the Club is for you.': 'Si vous êtes fondateur, ou si vous voulez créer de bonnes connexions avec des jeunes ambitieux et des entrepreneurs, et même promouvoir votre service avec notre accord, le Club est fait pour vous.',
    'Every collection already released': 'Toutes les collections déjà sorties',
    ', in one place.': ', au même endroit.',
    'Collections nobody else has:': 'Des collections que personne d’autre n’a :',
    '200+ artworks that are not sold on the site or anywhere else.': 'plus de 200 œuvres qui ne sont vendues ni sur le site ni ailleurs.',
    'Every upcoming collection': 'Chaque nouvelle collection',
    'lands in your members area when it comes out, at no extra cost. You get it before anyone else.':
        'arrive dans votre espace membres dès sa sortie, sans frais en plus. Vous l’avez avant tout le monde.',
    'I WANT IT ALL + VIP ACCESS': 'JE VEUX TOUT + L’ACCÈS VIP',
    'FOR': 'POUR',
    'Just a sample. The rest you only see inside.': 'Ce n’est qu’un échantillon. Le reste, vous le voyez à l’intérieur.',
    'See the difference:': 'Voyez la différence :',
    'Bought the Essential': 'Vous avez pris l’Essential',
    'Bought the Complete': 'Vous avez pris la Complete',
    'You, with the Complete Archive': 'Vous, avec le Complete Archive',
    'Wallpapers': 'Fonds d’écran',
    'your collection + 200+ exclusives': 'votre collection + plus de 200 exclusivités',
    'Collections already released': 'Collections déjà sorties',
    'only the one you chose': 'seulement celle choisie',
    'Exclusive collections (nobody else has them)': 'Collections exclusives (personne d’autre ne les a)',
    'VIP access to upcoming collections': 'Accès VIP aux prochaines collections',
    'pay again': 'payer à nouveau',
    'added to your members area, free': 'ajoutées à votre espace membres, gratuitement',
    'Pay once,': 'Payez une fois,',
    'almost nothing': 'presque rien',
    ', and never buy another collection again.': ', et n’achetez plus jamais d’autre collection.',
    'On the screens of people': 'Sur les écrans de ceux',
    'who have it': 'qui l’ont déjà',
    'Only on this page': 'Uniquement sur cette page',
    'Every collection, the exclusives and VIP access to everything still to come.':
        'Toutes les collections, les exclusivités et l’accès VIP à tout ce qui va sortir.',
    'All of VESPRO™, forever': 'Tout VESPRO™, pour toujours',
    'You keep your collection, every other one already released, the exclusives and each new collection that comes out from now on.':
        'Vous gardez votre collection, toutes les autres déjà sorties, les exclusivités et chaque nouvelle collection qui sortira à partir de maintenant.',
    'VIP Access:': 'Accès VIP :',
    'every future collection, without paying again': 'toutes les futures collections, sans repayer',
    'Exclusive collections nobody else has (200+ artworks)': 'Collections exclusives que personne d’autre n’a (plus de 200 œuvres)',
    'Art that never shows up on the site': 'De l’art qui n’apparaît jamais sur le site',
    'Phone, laptop, iPad and ultrawide': 'Smartphone, ordinateur, iPad et ultrawide',
    'Archive': 'Archive',
    '€ you already paid': '€ déjà payés',
    'Each new collection costs': 'Chaque nouvelle collection coûte',
    '. With VIP access, you': '. Avec l’accès VIP, vous',
    'never pay for another one': 'n’en payez plus jamais aucune',
    'Was': 'Avant',
    'Less than 18 cents per wallpaper.': 'Moins de 18 centimes par fond d’écran.',
    'Less than a lunch, for everything VESPRO™ has made and will make. What you paid today is already taken off.':
        'Moins qu’un déjeuner, pour tout ce que VESPRO™ a fait et fera. Ce que vous avez payé aujourd’hui est déjà déduit.',
    'No thanks, I will keep just my collection': 'Non merci, je garde juste ma collection',
    'Secure purchase · instant access': 'Achat sécurisé · accès immédiat',
    'Zero risk:': 'Zéro risque :',
    '7-day guarantee. Not for you? We refund everything.': 'Garantie de 7 jours. Ce n’est pas pour vous ? On vous rembourse tout.',
    'How can it be this cheap?': 'Pourquoi c’est si peu cher ?',
    'You are already a customer. We do not need to pay for ads to find you again, and that saving becomes your discount. This price only shows up now, on this page.':
        'Vous êtes déjà client. Nous n’avons pas besoin de payer de la pub pour vous retrouver, et cette économie devient votre réduction. Ce prix n’apparaît que maintenant, sur cette page.',
    '7-day guarantee. If you download it and it is not what you expected, just ask for a refund.':
        'Garantie de 7 jours. Si vous le téléchargez et que ce n’est pas ce que vous attendiez, il suffit de demander le remboursement.',
    'VESPRO™ · all rights reserved': 'VESPRO™ · tous droits réservés',

    # ===== upsell: copy nova de 10/12/2026 (compra aprovada e entregue, aviso para não sair da página) =====
    '✓ Payment approved. Your': '✓ Paiement validé. Votre',
    'has already been sent to your email.': 'a déjà été envoyée sur votre e-mail.',
    'Don&#39;t close this page yet:': 'Ne fermez pas encore cette page :',
    'this customer price is a one-time offer. If you leave, the Archive goes back to its regular price and this offer will not come back.':
        'ce prix client est une offre unique. Si vous partez, l’Archive revient à son prix normal et cette offre ne reviendra pas.',
    'Your purchase is': 'Votre achat est',
    'confirmed': 'confirmé',
    'You do not need to do anything else: your collection is already on its way to your email. If you bought, it is because you trusted VESPRO™ and loved the art. That means a lot to us.':
        'Vous n’avez rien d’autre à faire : votre collection est déjà en route vers votre e-mail. Si vous avez acheté, c’est que vous avez fait confiance à VESPRO™ et que l’art vous a plu. Ça compte beaucoup pour nous.',
    'An invitation for customers only · optional': 'Une invitation réservée aux clients · facultative',
    'Want': 'Envie d’avoir',
    'every': 'toutes les',
    'VESPRO™ collection?': 'collections VESPRO™ ?',
    '. Since you just bought, you get the customer price.': '. Comme vous venez d’acheter, vous avez le prix client.',
    'Customer price': 'Prix client',
    'One-time, separate payment. Your': 'Paiement unique et séparé. Votre',
    'is already paid for and yours, whether you accept or not.': 'est déjà payée et à vous, que vous acceptiez ou non.',
    'YES, I WANT EVERY COLLECTION': 'OUI, JE VEUX TOUTES LES COLLECTIONS',
    'Regular price': 'Prix normal',
    '· for you, as a customer:': '· pour vous, en tant que client :',
    'Less than a lunch, for everything VESPRO™ has made and will make.': 'Moins qu’un déjeuner, pour tout ce que VESPRO™ a fait et fera.',
    'No thanks, I will keep just my collection (it has already been sent)': 'Non merci, je garde juste ma collection (elle est déjà envoyée)',
    'Do I need to buy this to get my collection?': 'Je dois acheter ça pour recevoir ma collection ?',
    'No. Your collection is already paid for and sent to your email. The Archive is an extra, only for those who want it all.':
        'Non. Votre collection est déjà payée et envoyée sur votre e-mail. L’Archive est un extra, seulement pour ceux qui veulent tout.',
    'You are already a customer. We do not need to pay for ads to find you again, and that saving becomes your discount. This customer price is only valid on this page: after that the Archive goes back to its regular price and this offer will not come back.':
        'Vous êtes déjà client. Nous n’avons pas besoin de payer de la pub pour vous retrouver, et cette économie devient votre réduction. Ce prix client n’est valable que sur cette page : ensuite, l’Archive revient à son prix normal et cette offre ne reviendra pas.',

    # ===== downsell Collections + 200 Exclusives =====
    'VESPRO™ Collections + 200 exclusives | only on this page': 'Collections VESPRO™ + 200 exclusivités | uniquement sur cette page',
    'Hold on. Before you go, there is one last offer that only shows up': 'Attendez. Avant de partir, il reste une dernière offre qui n’apparaît',
    'here': 'qu’ici',
    'Fine, the VIP': 'D’accord, le VIP',
    'can wait': 'peut attendre',
    'We get it. But here is the thing: you can still take the collections missing from your order and the 200+ paintings we never show in our ads, for much less.':
        'On comprend. Mais voilà : vous pouvez encore prendre les collections qui manquent à votre commande et les plus de 200 peintures qu’on ne montre jamais dans nos pubs, pour beaucoup moins.',
    'Done, your purchase is confirmed!': 'C’est fait, votre achat est confirmé !',
    'Your collection is ready in the members area:': 'Votre collection vous attend dans l’espace membres :',
    '(log in with the email you used).': '(connectez-vous avec l’e-mail utilisé à l’achat).',
    'The ones you are missing +': 'Celles qui vous manquent +',
    '200 exclusives': '200 exclusivités',
    'You get everything VESPRO™ has released that is not yours yet. The only thing left out is the collections still to come: those belong to VIP Access.':
        'Vous avez tout ce que VESPRO™ a sorti et que vous n’avez pas encore. Seules les collections à venir restent en dehors : elles font partie de l’accès VIP.',
    'What you get': 'Ce que vous recevez',
    'Signature Collection:': 'Signature Collection :',
    '150 oil paintings, the main collection.': '150 peintures à l’huile, la collection principale.',
    'Shadows:': 'Shadows :',
    'the black and white side of VESPRO™.': 'le côté noir et blanc de VESPRO™.',
    'Sporting:': 'Sporting :',
    'cars, speed and sport.': 'voitures, vitesse et sport.',
    'VESPRO Movies:': 'VESPRO Movies :',
    '80 scenes from films and series.': '80 scènes de films et de séries.',
    '200+ exclusives:': 'Plus de 200 exclusivités :',
    'the paintings that never show up on the site or in our ads.': 'les peintures qui n’apparaissent jamais sur le site ni dans nos pubs.',
    'GET THE COLLECTIONS': 'JE PRENDS LES COLLECTIONS',
    'The collections + 200 exclusives': 'Les collections + 200 exclusivités',
    'Everything released so far, without VIP access to the next ones.': 'Tout ce qui est sorti jusqu’ici, sans l’accès VIP aux prochaines.',
    'More than 600 oil paintings, all at once': 'Plus de 600 peintures à l’huile, d’un seul coup',
    'You keep your collection, plus every other one already released and the 200+ that stay off the site.':
        'Vous gardez votre collection, plus toutes les autres déjà sorties et les plus de 200 qui restent hors du site.',
    'Signature Collection: 150 paintings': 'Signature Collection : 150 peintures',
    'Shadows, in black and white': 'Shadows, en noir et blanc',
    'Sporting, sport and speed': 'Sporting, sport et vitesse',
    'VESPRO Movies: 80 scenes from films and series': 'VESPRO Movies : 80 scènes de films et de séries',
    '200+ exclusives that never show up on the site': 'Plus de 200 exclusivités qui n’apparaissent jamais sur le site',
    'Phone and laptop, all in one place: your members area': 'Smartphone et ordinateur, tout au même endroit : votre espace membres',
    'Bought separately, these collections cost': 'Achetées séparément, ces collections coûtent',
    'Pay once. No subscription, no monthly fee.': 'Vous payez une fois. Sans abonnement, sans mensualité.',
    'GET THE COLLECTIONS + 200 EXCLUSIVES': 'JE PRENDS LES COLLECTIONS + 200 EXCLUSIVITÉS',
    'Why is it cheaper than the VIP?': 'Pourquoi c’est moins cher que le VIP ?',
    'Because the collections still to come are not included here. And if you know us, you know we do not do fake scarcity. This price only shows up now, after your purchase.':
        'Parce que les collections à venir ne sont pas incluses ici. Et si vous nous connaissez, vous savez qu’on n’invente pas de fausse rareté. Ce prix n’apparaît que maintenant, après votre achat.',
}

ATRIBUTOS = {
    'Customer price': 'Prix client',
    'Exclusive wallpapers painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        'Fonds d’écran exclusifs peints à l’huile en impasto pour votre ordinateur et votre smartphone. 4K, téléchargement immédiat, paiement unique.',
    'Turn your screen into a painting | VESPRO': 'Transformez votre écran en une peinture | VESPRO',
    '75 wallpapers painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        '75 fonds d’écran peints à l’huile en impasto pour votre ordinateur et votre smartphone. 4K, téléchargement immédiat, paiement unique.',
    'Wallpapers inspired by cinema, painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        'Fonds d’écran inspirés du cinéma, peints à l’huile en impasto pour votre ordinateur et votre smartphone. 4K, téléchargement immédiat, paiement unique.',
    '80+ movie scenes painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        'Plus de 80 scènes de cinéma peintes à l’huile en impasto pour votre ordinateur et votre smartphone. 4K, téléchargement immédiat, paiement unique.',
    'Impasto wallpaper preview for laptop': 'Aperçu du fond d’écran impasto pour ordinateur',
    'Impasto wallpaper preview for phone': 'Aperçu du fond d’écran impasto pour smartphone',
    'Monitor and laptop with the default wallpaper': 'Écran et ordinateur portable avec le fond d’écran d’origine',
    'The same monitor and laptop with a VESPRO impasto oil painting': 'Le même écran et le même ordinateur avec une peinture à l’huile impasto VESPRO',
    'Customer with Vespro wallpapers on three monitors': 'Client avec des fonds d’écran Vespro sur trois écrans',
    'Customer with a Vespro wallpaper on a laptop on the desk': 'Client avec un fond d’écran Vespro sur son ordinateur portable, posé sur le bureau',
    'Customer with the cat wallpaper on two monitors': 'Client avec le fond d’écran du chat sur deux écrans',
    'Customer with a Vespro wallpaper on a two monitor setup': 'Client avec un fond d’écran Vespro sur un setup à deux écrans',
    'Customer with a black and white Vespro wallpaper on a laptop': 'Client avec un fond d’écran Vespro en noir et blanc sur son ordinateur portable',
    'Customer with a Vespro wallpaper on a laptop desktop': 'Client avec un fond d’écran Vespro sur le bureau de son ordinateur portable',
    'Customer with a Vespro wallpaper on a tablet': 'Client avec un fond d’écran Vespro sur une tablette',
    'WhatsApp conversation: a customer shares a photo of their laptop with the wallpaper and says they love it':
        'Conversation WhatsApp : un client partage une photo de son ordinateur avec le fond d’écran et dit qu’il l’adore',
    'Instagram conversation: a customer bought all the collections and shows a slideshow that switches every 30 minutes':
        'Conversation Instagram : un client a acheté toutes les collections et montre un diaporama qui change toutes les 30 minutes',
    'Instagram conversation: a customer shares a video of their new wallpaper and says it looks amazing':
        'Conversation Instagram : un client partage une vidéo de son nouveau fond d’écran et dit que c’est superbe',
    'Instagram conversation: a customer shares a multi-monitor setup and says the result is insane':
        'Conversation Instagram : un client partage son setup à plusieurs écrans et dit que le résultat est dingue',
    'WhatsApp conversation: a customer says their PC looks much better and praises the wallpapers':
        'Conversation WhatsApp : un client dit que son PC est bien plus beau et fait l’éloge des fonds d’écran',
    'Instagram conversation: a customer bought today and shares the wallpaper on a laptop':
        'Conversation Instagram : un client a acheté aujourd’hui et partage le fond d’écran sur son ordinateur',
    'Instagram conversation: a customer shares their setup and calls it the best wallpaper ever':
        'Conversation Instagram : un client partage son setup et dit que c’est le meilleur fond d’écran qu’il ait eu',
    'Close': 'Fermer',
    'VESPRO, back to top': 'VESPRO, retour en haut',
    'VESPRO Complete Archive': 'VESPRO Complete Archive',
    'How the discount works': 'Comment marche la réduction',
    'Some artworks from the Complete Archive': 'Quelques œuvres du Complete Archive',
    'Customer setup photos': 'Photos de setups de clients',
    'Customer with VESPRO wallpapers on three monitors': 'Client avec des fonds d’écran VESPRO sur trois écrans',
    'Customer with a VESPRO wallpaper on a two monitor setup': 'Client avec un fond d’écran VESPRO sur un setup à deux écrans',
    'VESPRO collections + 200 exclusives': 'Collections VESPRO + 200 exclusivités',
    'Some artworks from the collections': 'Quelques œuvres des collections',
}

# textos que ficam iguais (marca, nomes de aparelho, endereço)
MANTER = {'VESPRO', 'iPad', 'members.vesprowallpapers.com', 'Ultrawide 21:9', 'Ultrawide', '#060a10'}
