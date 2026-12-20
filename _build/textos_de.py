# Tradução das páginas dos EUA para o alemão (usada por _build/gerar_de.py). Tratamento "du", sem travessões.
# Chave = texto da página dos EUA como aparece entre as tags (espaços juntados), já com o preço em euro e com os preços da
# Alemanha (PRECOS do gerar_de.py, ex.: 7,90 €).
# Nomes de produto ficam em inglês (Essential Collection, Complete Collection, Complete Archive, Signature Collection,
# Shadows, Sporting, VESPRO Movies™), iguais aos da KashPay e da área de membros.

# parágrafos da frase que acende palavra por palavra ('|' = quebra de linha)
FRASE_ANIMADA = [
    'Die Idee war nie, „einfach noch ein Wallpaper“ zu machen.',
    'Jedes Stück soll aussehen wie echte Farbe: dicke Pinselstriche, Textur, Schatten, Licht und jede Menge Tiefe.',
    'Die Art Bild, bei der du zweimal hinschaust, weil es sich anfühlt, als wäre ein Gemälde in deinem Bildschirm.',
    'Und da wir sowieso den Großteil des Tages auf Laptop und Handy schauen...|kann es auch einfach schön sein.',
]

TEXTOS = {
    # ===== página principal (index) e Movies =====
    'VESPRO | 75 Oil Painting Wallpapers': 'VESPRO | 75 Wallpaper in Ölmalerei',
    'VESPRO | Movie Wallpapers in Oil Painting': 'VESPRO | Film Wallpaper in Ölmalerei',
    'Turn your screen into a': 'Verwandle deinen Bildschirm in ein',
    'painting': 'Gemälde',
    '75 wallpapers painted in impasto oil, made to look truly beautiful on your laptop and phone.':
        '75 Wallpaper in Impasto Ölmalerei, gemacht, um auf deinem Laptop und Handy richtig schön auszusehen.',
    'Texture, brushstrokes and colors that make your screen feel brand new.':
        'Textur, Pinselstriche und Farben, die deinen Bildschirm wie neu wirken lassen.',
    '80+ scenes from films and series that defined an era, painted in impasto oil for your laptop and phone.':
        '80+ Szenen aus Filmen und Serien, die eine Ära geprägt haben, in Impasto Ölmalerei für deinen Laptop und dein Handy.',
    'Texture, brushstrokes and that cinematic light that makes your screen feel brand new.':
        'Textur, Pinselstriche und dieses Kinolicht, das deinen Bildschirm wie neu wirken lässt.',
    'GET THE COLLECTION FOR 7,90 €': 'KOLLEKTION FÜR 7,90 € HOLEN',
    'Instant download · Mac, Windows, iPhone and Android · one-time payment':
        'Sofort Download · Mac, Windows, iPhone und Android · Einmalzahlung',
    'A few of our': 'Ein paar unserer',
    'favorites': 'Lieblinge',
    'Here is a taste of what is inside the collection.': 'Ein kleiner Vorgeschmack auf die Kollektion.',
    'On the site they are compressed. When you download, you get everything at full resolution.':
        'Auf der Seite sind sie komprimiert. Beim Download bekommst du alles in voller Auflösung.',
    'Laptop': 'Laptop',
    'Phone': 'Handy',
    'And these are just a few.': 'Und das sind nur ein paar davon.',
    '75 paintings in the Essential and 150 in the Complete.': '75 Gemälde in der Essential und 150 in der Complete.',
    '80+ movie artworks in VESPRO Movies™, plus 150 wallpapers in the VESPRO Signature Collection™.':
        '80+ Filmmotive in VESPRO Movies™, dazu 150 Wallpaper in der VESPRO Signature Collection™.',
    'I WANT TO SEE THEM ALL': 'ICH WILL ALLE SEHEN',
    'It changes more than you': 'Es verändert mehr, als du',
    'think.': 'denkst.',
    'Drag to the side and compare.': 'Zieh zur Seite und vergleiche.',
    'On one side, a regular wallpaper.': 'Auf der einen Seite ein normales Wallpaper.',
    'On the other, one of the paintings from the collection.': 'Auf der anderen eines der Gemälde aus der Kollektion.',
    'Before': 'Vorher',
    'After': 'Nachher',
    'I WANT MY SCREEN TO LOOK LIKE THIS': 'SO SOLL MEIN BILDSCHIRM AUSSEHEN',
    'What is in the': 'Das steckt in der',
    'collection': 'Kollektion',
    '75 artworks': '75 Kunstwerke',
    'Paintings in different styles and compositions, all with the impasto oil look.':
        'Gemälde in verschiedenen Stilen und Kompositionen, alle im Look der Impasto Ölmalerei.',
    'Darker, lighter, classic, abstract and plenty that look incredible on a big screen.':
        'Dunkler, heller, klassisch, abstrakt und viele, die auf einem großen Bildschirm unglaublich aussehen.',
    '80+ movie artworks': '80+ Filmmotive',
    'Scenes from films and series that defined an era, all repainted in impasto oil.':
        'Szenen aus Filmen und Serien, die eine Ära geprägt haben, alle neu gemalt in Impasto Öl.',
    'Mafia, casinos, the perfect heist, a hero in the city at night and plenty that look incredible on a big screen.':
        'Mafia, Casinos, der perfekte Coup, ein Held in der nächtlichen Stadt und viele, die auf einem großen Bildschirm unglaublich aussehen.',
    'All in 4K': 'Alles in 4K',
    'The laptop versions come in 3840 × 2160.': 'Die Laptop Versionen kommen in 3840 × 2160.',
    'Sharp on a MacBook, a Windows laptop or a monitor.': 'Gestochen scharf auf MacBook, Windows Laptop oder Monitor.',
    'Phone versions included': 'Handy Versionen inklusive',
    'The same artworks, adapted for a vertical screen.': 'Dieselben Kunstwerke, angepasst an den Hochformat Bildschirm.',
    'Not just the image cut down the middle.': 'Nicht einfach das Bild in der Mitte abgeschnitten.',
    'Download and go': 'Herunterladen und fertig',
    'As soon as your payment is approved, you get access.': 'Sobald deine Zahlung bestätigt ist, bekommst du Zugang.',
    'Files are sorted by format, so your folders never turn into a mess.':
        'Die Dateien sind nach Format sortiert, damit deine Ordner nie im Chaos enden.',
    'The Vespro': 'Die Vespro',
    'community': 'Community',
    'People who have already upgraded their screens and sent us a photo.':
        'Menschen, die ihren Bildschirm schon verwandelt und uns ein Foto geschickt haben.',
    'Send yours and it goes up on the wall.': 'Schick uns deins und es kommt an die Wand.',
    'Customer photo': 'Kundenfoto',
    'Took a photo of your screen? Send it to us on WhatsApp and we will add it to the wall.':
        'Ein Foto von deinem Bildschirm gemacht? Schick es uns per WhatsApp und wir hängen es an die Wand.',
    'I WANT MINE': 'ICH WILL MEINS',
    'Choose your': 'Wähle deine',
    'It is a one-time payment.': 'Es ist eine Einmalzahlung.',
    'No subscription, no monthly fee and no recurring charges.': 'Kein Abo, keine Monatsgebühr und keine wiederkehrenden Abbuchungen.',
    'Essential Collection': 'Essential Collection',
    'For those who just want the art, simple as that.': 'Für alle, die einfach nur die Kunst wollen.',
    'One-time payment': 'Einmalzahlung',
    '75 wallpapers': '75 Wallpaper',
    '4K laptop version': '4K Laptop Version',
    'Phone version': 'Handy Version',
    'Mac, Windows, iPhone and Android': 'Mac, Windows, iPhone und Android',
    'Instant download': 'Sofort Download',
    'Lifetime access': 'Lebenslanger Zugang',
    '7-day guarantee': '7 Tage Garantie',
    'GET THE ESSENTIAL': 'ESSENTIAL HOLEN',
    'Most popular': 'Am beliebtesten',
    'Complete Collection': 'Complete Collection',
    'For those who want the whole collection.': 'Für alle, die die ganze Kollektion wollen.',
    '150 wallpapers': '150 Wallpaper',
    'You get every Essential artwork plus all the other versions and formats we made.':
        'Du bekommst jedes Kunstwerk der Essential und dazu alle anderen Versionen und Formate, die wir gemacht haben.',
    '150 wallpapers in 4K': '150 Wallpaper in 4K',
    'Original versions + exclusive variations': 'Originalversionen + exklusive Varianten',
    'Phone and laptop': 'Handy und Laptop',
    'Lock screen': 'Sperrbildschirm',
    'Guide to change your wallpaper automatically': 'Anleitung, um dein Wallpaper automatisch zu wechseln',
    'Weekly updates': 'Wöchentliche Updates',
    '30-day guarantee': '30 Tage Garantie',
    'That is less than 14 cents per wallpaper.': 'Das sind weniger als 14 Cent pro Wallpaper.',
    'That is less than 9 cents per wallpaper.': 'Das sind weniger als 9 Cent pro Wallpaper.',
    'GET THE COMPLETE COLLECTION': 'COMPLETE COLLECTION HOLEN',
    'Secure checkout · instant access': 'Sichere Bezahlung · sofortiger Zugang',
    'If you download it and it is not what you expected, just ask for a refund within the guarantee period.':
        'Wenn es nach dem Download nicht deinen Erwartungen entspricht, fordere einfach innerhalb der Garantiezeit dein Geld zurück.',
    'Before you continue...': 'Bevor du weitermachst...',
    'You picked the 7,90 € collection.': 'Du hast die Kollektion für 7,90 € gewählt.',
    'But for just 5 € more, you can take the': 'Aber für nur 5 € mehr bekommst du die',
    'Complete': 'Complete',
    'On top of the 75 artworks, you get:': 'Zusätzlich zu den 75 Kunstwerken bekommst du:',
    '150 wallpapers in total': '150 Wallpaper insgesamt',
    'Extra versions of the paintings': 'Extra Versionen der Gemälde',
    'Lock screens': 'Sperrbildschirme',
    'Auto-change guide': 'Anleitung zum automatischen Wechsel',
    'Today, 11,90 €': 'Heute 11,90 €',
    'Only 5 € more than the collection you picked.': 'Nur 5 € mehr als die Kollektion, die du gewählt hast.',
    'YES, I WANT THE COMPLETE': 'JA, ICH WILL DIE COMPLETE',
    'no thanks, I will stick with the Essential': 'nein danke, ich bleibe bei der Essential',
    'Still': 'Noch',
    'unsure?': 'unsicher?',
    'How do I get the wallpapers?': 'Wie bekomme ich die Wallpaper?',
    'Instantly. As soon as your payment is approved, you get access to download everything straight to your device. No waiting and no shipping.':
        'Sofort. Sobald deine Zahlung bestätigt ist, kannst du alles direkt auf dein Gerät herunterladen. Kein Warten und kein Versand.',
    'Does it work on my phone and computer?': 'Funktioniert es auf meinem Handy und Computer?',
    'Yes. Every wallpaper comes in a vertical version for phones (iPhone and Android) and a horizontal 4K version for Mac, Windows and laptops.':
        'Ja. Jedes Wallpaper gibt es im Hochformat fürs Handy (iPhone und Android) und im Querformat in 4K für Mac, Windows und Laptops.',
    'Is it a one-time payment or a subscription?': 'Ist es eine Einmalzahlung oder ein Abo?',
    'A one-time payment. You pay once and get lifetime access, with no subscription and no recurring charges.':
        'Eine Einmalzahlung. Du zahlst einmal und hast lebenslangen Zugang, ohne Abo und ohne wiederkehrende Abbuchungen.',
    'What is the difference between the Essential and the Complete Collection?':
        'Was ist der Unterschied zwischen der Essential und der Complete Collection?',
    'The Essential has 75 wallpapers in 4K. The Complete has twice as many (150), with every painting also in a Gold version, plus ultrawide, iPad and lock screen formats, bonuses and an extended guarantee.':
        'Die Essential hat 75 Wallpaper in 4K. Die Complete hat doppelt so viele (150), jedes Gemälde auch in einer Gold Version, dazu Ultrawide, iPad und Sperrbildschirm Formate, Boni und eine verlängerte Garantie.',
    'What if I do not like it?': 'Und wenn es mir nicht gefällt?',
    'You are covered by our guarantee. If you are not happy for any reason, just ask for a refund within the guarantee period and we will give you 100% of your money back. All the risk is on us.':
        'Du bist durch unsere Garantie geschützt. Wenn du aus irgendeinem Grund nicht zufrieden bist, fordere innerhalb der Garantiezeit dein Geld zurück und du bekommst 100% erstattet. Das ganze Risiko liegt bei uns.',
    '© 2026 VESPRO. All rights reserved.': '© 2026 VESPRO. Alle Rechte vorbehalten.',
    'Privacy': 'Datenschutz',
    'Terms': 'AGB',
    'Contact': 'Kontakt',
    '75 wallpapers in 4K': '75 Wallpaper in 4K',
    'from 7,90 €': 'ab 7,90 €',
    'GET THE COLLECTION': 'KOLLEKTION HOLEN',
    # Movies
    'VESPRO Movies™': 'VESPRO Movies™',
    'For those who just want the movie artworks.': 'Für alle, die nur die Filmmotive wollen.',
    'GET VESPRO MOVIES': 'VESPRO MOVIES HOLEN',
    '+ VESPRO Signature Collection™': '+ VESPRO Signature Collection™',
    'For those who want the movie artworks and the whole VESPRO™ collection.':
        'Für alle, die die Filmmotive und die ganze VESPRO™ Kollektion wollen.',
    '80+ movie artworks + 150 wallpapers': '80+ Filmmotive + 150 Wallpaper',
    'You get VESPRO Movies™ plus the 150 wallpapers of the VESPRO Signature Collection™, with every version and format.':
        'Du bekommst VESPRO Movies™ und dazu die 150 Wallpaper der VESPRO Signature Collection™, in allen Versionen und Formaten.',
    'VESPRO Movies™ + VESPRO Signature Collection™ (150 wallpapers) in 4K':
        'VESPRO Movies™ + VESPRO Signature Collection™ (150 Wallpaper) in 4K',
    'GET MOVIES + SIGNATURE': 'MOVIES + SIGNATURE HOLEN',
    'But for just 5 € more, you also get the': 'Aber für nur 5 € mehr bekommst du auch die',
    'Signature Collection': 'Signature Collection',
    'On top of the movie artworks, you get:': 'Zusätzlich zu den Filmmotiven bekommst du:',
    '150 wallpapers from the VESPRO Signature Collection™': '150 Wallpaper aus der VESPRO Signature Collection™',
    'YES, I WANT MOVIES + SIGNATURE': 'JA, ICH WILL MOVIES + SIGNATURE',
    'no thanks, just VESPRO Movies™': 'nein danke, nur VESPRO Movies™',
    'What is the difference between VESPRO Movies™ alone and with the VESPRO Signature Collection™?':
        'Was ist der Unterschied zwischen VESPRO Movies™ allein und mit der VESPRO Signature Collection™?',
    'VESPRO Movies™ has 80+ movie artworks in 4K. With the VESPRO Signature Collection™, you get those artworks plus 150 wallpapers, with a Gold version, ultrawide, iPad and lock screen formats, bonuses and an extended guarantee.':
        'VESPRO Movies™ hat 80+ Filmmotive in 4K. Mit der VESPRO Signature Collection™ bekommst du diese Motive und dazu 150 Wallpaper, mit Gold Version, Ultrawide, iPad und Sperrbildschirm Formaten, Boni und einer verlängerten Garantie.',
    '80+ movie wallpapers': '80+ Film Wallpaper',

    # ===== upsell Complete Archive =====
    'VESPRO™ Complete Archive | only on this page': 'VESPRO™ Complete Archive | nur auf dieser Seite',
    'Hold on, your wallpapers are already on their way. Read this page, because it self-destructs once you':
        'Moment, deine Wallpaper sind schon unterwegs. Lies diese Seite, denn sie verschwindet, sobald du sie',
    'leave': 'verlässt',
    'Thank you for': 'Danke für dein',
    'trusting': 'Vertrauen',
    'us': '',
    'If you bought, it is because you trusted VESPRO™ and loved the art. That means a lot to us.':
        'Wenn du gekauft hast, dann weil du VESPRO™ vertraust und die Kunst liebst. Das bedeutet uns viel.',
    '500+ customers': '500+ Kunden',
    'have already bought from us, and now you are part of this community. Welcome!':
        'haben schon bei uns gekauft, und jetzt gehörst du zu dieser Community. Willkommen!',
    'Wait, there is': 'Warte, da ist noch',
    'one more thing': 'eine Sache',
    'Your collection from today': 'Deine Kollektion von heute',
    'becomes free': 'wird gratis',
    'With the Complete Archive you get': 'Mit dem Complete Archive bekommst du',
    'every VESPRO™ collection': 'jede VESPRO™ Kollektion',
    ', the exclusives nobody else has and': ', die Exklusiven, die sonst niemand hat, und',
    'VIP access to every collection still to come': 'VIP Zugang zu jeder Kollektion, die noch kommt',
    '. And what you paid today for the': '. Und was du heute für die',
    'becomes a discount.': 'bezahlt hast, wird zum Rabatt.',
    'Already paid': 'Schon bezahlt',
    'Left to pay': 'Noch zu zahlen',
    'Full Complete Archive:': 'Complete Archive gesamt:',
    'Complete Archive': 'Complete Archive',
    'You already paid': 'Schon bezahlt',
    'You pay now': 'Du zahlst jetzt',
    'You got one collection. For': 'Du hast eine Kollektion. Für',
    ', you get': ' bekommst du',
    'all of them': 'alle',
    ': the ones already out, the next ones and the art that never even shows up on the site.':
        ': die schon erschienenen, die nächsten und die Kunst, die nie auf der Seite auftaucht.',
    'VIP Access': 'VIP Zugang',
    # coleção nova de 05/01/2027 e VESPRO Digital Club (20/12/2026)
    'New collection on January 5:': 'Neue Kollektion am 5. Januar:',
    'added to your members area as soon as it drops.': 'landet bei Erscheinen direkt in deinem Mitgliederbereich.',
    'VESPRO Digital Club:': 'VESPRO Digital Club:',
    'our exclusive community, opening now.': 'unsere exklusive Community, die gerade startet.',
    'Coming soon:': 'Bald da:',
    'Digital Club': 'Digital Club',
    'VESPRO Digital Club': 'VESPRO Digital Club',
    'We are opening an exclusive VESPRO™ community': 'Wir eröffnen eine exklusive VESPRO™ Community',
    ', and a new collection arrives on January 5': ', und am 5. Januar kommt eine neue Kollektion',
    '. This is still the pre-launch: get VIP Access now and you already lock in': '. Das ist noch die Phase vor dem Start: Wer sich jetzt den VIP Zugang holt, sichert sich schon',
    'both': 'beides',
    'your spot in the Club': 'den Platz im Club',
    'Come on, you are not going to let this one slip away, are you?': 'Hey, das lässt du dir doch nicht entgehen, oder?',
    'If you are a founder, or want to build good connections with ambitious young people and entrepreneurs, and even promote your own service with our approval, the Club is for you.': 'Wenn du selbst gründest oder gute Kontakte zu jungen, ehrgeizigen Leuten und Unternehmern knüpfen und mit unserer Zustimmung sogar deinen eigenen Service bewerben willst, ist der Club genau das Richtige für dich.',
    'Every collection already released': 'Jede bereits erschienene Kollektion',
    ', in one place.': ', an einem Ort.',
    'Collections nobody else has:': 'Kollektionen, die sonst niemand hat:',
    '200+ artworks that are not sold on the site or anywhere else.': '200+ Kunstwerke, die weder auf der Seite noch sonst wo verkauft werden.',
    'Every upcoming collection': 'Jede kommende Kollektion',
    'lands in your members area when it comes out, at no extra cost. You get it before anyone else.':
        'landet bei Erscheinen in deinem Mitgliederbereich, ohne Aufpreis. Du bekommst sie vor allen anderen.',
    'I WANT IT ALL + VIP ACCESS': 'ICH WILL ALLES + VIP ZUGANG',
    'FOR': 'FÜR',
    'Just a sample. The rest you only see inside.': 'Nur eine Kostprobe. Den Rest siehst du erst drinnen.',
    'See the difference:': 'Sieh den Unterschied:',
    'Bought the Essential': 'Essential gekauft',
    'Bought the Complete': 'Complete gekauft',
    'You, with the Complete Archive': 'Du, mit dem Complete Archive',
    'Wallpapers': 'Wallpaper',
    'your collection + 200+ exclusives': 'deine Kollektion + 200+ Exklusive',
    'Collections already released': 'Bereits erschienene Kollektionen',
    'only the one you chose': 'nur die gewählte',
    'Exclusive collections (nobody else has them)': 'Exklusive Kollektionen (hat sonst niemand)',
    'VIP access to upcoming collections': 'VIP Zugang zu kommenden Kollektionen',
    'pay again': 'erneut zahlen',
    'added to your members area, free': 'gratis in deinem Mitglieder&shy;bereich',
    'Pay once,': 'Zahl einmal',
    'almost nothing': 'fast nichts',
    ', and never buy another collection again.': ' und kauf nie wieder eine Kollektion.',
    'On the screens of people': 'Auf den Bildschirmen von Leuten,',
    'who have it': 'die es haben',
    'Only on this page': 'Nur auf dieser Seite',
    'Every collection, the exclusives and VIP access to everything still to come.':
        'Jede Kollektion, die Exklusiven und VIP Zugang zu allem, was noch kommt.',
    'All of VESPRO™, forever': 'Ganz VESPRO™, für immer',
    'You keep your collection, every other one already released, the exclusives and each new collection that comes out from now on.':
        'Du behältst deine Kollektion, jede andere bereits erschienene, die Exklusiven und jede neue Kollektion, die ab jetzt erscheint.',
    'VIP Access:': 'VIP Zugang:',
    'every future collection, without paying again': 'jede zukünftige Kollektion, ohne erneut zu zahlen',
    'Exclusive collections nobody else has (200+ artworks)': 'Exklusive Kollektionen, die sonst niemand hat (200+ Kunstwerke)',
    'Art that never shows up on the site': 'Kunst, die nie auf der Seite auftaucht',
    'Phone, laptop, iPad and ultrawide': 'Handy, Laptop, iPad und Ultrawide',
    'Archive': 'Archive',
    '€ you already paid': '€ schon bezahlt',
    'Each new collection costs': 'Jede neue Kollektion kostet',
    '. With VIP access, you': '. Mit VIP Zugang',
    'never pay for another one': 'zahlst du nie wieder für eine',
    'Was': 'Statt',
    'Less than 18 cents per wallpaper.': 'Weniger als 18 Cent pro Wallpaper.',
    'Less than a lunch, for everything VESPRO™ has made and will make. What you paid today is already taken off.':
        'Weniger als ein Mittagessen, für alles, was VESPRO™ gemacht hat und noch machen wird. Was du heute bezahlt hast, ist schon abgezogen.',
    'No thanks, I will keep just my collection': 'Nein danke, ich behalte nur meine Kollektion',
    'Secure purchase · instant access': 'Sicherer Kauf · sofortiger Zugang',
    'Zero risk:': 'Null Risiko:',
    '7-day guarantee. Not for you? We refund everything.': '7 Tage Garantie. Nichts für dich? Wir erstatten alles.',
    'How can it be this cheap?': 'Wie kann das so günstig sein?',
    'You are already a customer. We do not need to pay for ads to find you again, and that saving becomes your discount. This price only shows up now, on this page.':
        'Du bist schon Kunde. Wir müssen keine Werbung bezahlen, um dich wiederzufinden, und diese Ersparnis wird zu deinem Rabatt. Dieser Preis erscheint nur jetzt, auf dieser Seite.',
    '7-day guarantee. If you download it and it is not what you expected, just ask for a refund.':
        '7 Tage Garantie. Wenn es nach dem Download nicht deinen Erwartungen entspricht, fordere einfach dein Geld zurück.',
    'VESPRO™ · all rights reserved': 'VESPRO™ · alle Rechte vorbehalten',

    # ===== upsell: copy nova de 10/12/2026 (compra aprovada e entregue, aviso para não sair da página) =====
    '✓ Payment approved. Your': '✓ Zahlung bestätigt. Deine',
    'has already been sent to your email.': 'wurde schon an deine E-Mail geschickt.',
    'Don&#39;t close this page yet:': 'Schließ diese Seite noch nicht:',
    'this customer price is a one-time offer. If you leave, the Archive goes back to its regular price and this offer will not come back.':
        'Dieser Kundenpreis ist ein einmaliges Angebot. Wenn du gehst, kostet das Archive wieder den normalen Preis, und dieses Angebot kommt nicht wieder.',
    'Your purchase is': 'Dein Kauf ist',
    'confirmed': 'bestätigt',
    'You do not need to do anything else: your collection is already on its way to your email. If you bought, it is because you trusted VESPRO™ and loved the art. That means a lot to us.':
        'Du musst nichts weiter tun: Deine Kollektion ist schon unterwegs in dein Postfach. Wenn du gekauft hast, dann weil du VESPRO™ vertraust und dir die Kunst gefällt. Das bedeutet uns viel.',
    'An invitation for customers only · optional': 'Eine Einladung nur für Kunden · optional',
    'Want': 'Willst du',
    'every': 'jede',
    'VESPRO™ collection?': 'VESPRO™ Kollektion?',
    '. Since you just bought, you get the customer price.': '. Weil du gerade gekauft hast, bekommst du den Kundenpreis.',
    'Customer price': 'Kundenpreis',
    'One-time, separate payment. Your': 'Einmalige, separate Zahlung. Deine',
    'is already paid for and yours, whether you accept or not.': 'ist schon bezahlt und gehört dir, egal ob du annimmst oder nicht.',
    'YES, I WANT EVERY COLLECTION': 'JA, ICH WILL JEDE KOLLEKTION',
    'Regular price': 'Normaler Preis',
    '· for you, as a customer:': '· für dich als Kunde:',
    'Less than a lunch, for everything VESPRO™ has made and will make.': 'Weniger als ein Mittagessen, für alles, was VESPRO™ gemacht hat und noch machen wird.',
    'No thanks, I will keep just my collection (it has already been sent)': 'Nein danke, ich behalte nur meine Kollektion (sie wurde schon verschickt)',
    'Do I need to buy this to get my collection?': 'Muss ich das kaufen, um meine Kollektion zu bekommen?',
    'No. Your collection is already paid for and sent to your email. The Archive is an extra, only for those who want it all.':
        'Nein. Deine Kollektion ist schon bezahlt und an deine E-Mail geschickt. Das Archive ist ein Extra, nur für alle, die alles wollen.',
    'You are already a customer. We do not need to pay for ads to find you again, and that saving becomes your discount. This customer price is only valid on this page: after that the Archive goes back to its regular price and this offer will not come back.':
        'Du bist schon Kunde. Wir müssen keine Werbung bezahlen, um dich wiederzufinden, und diese Ersparnis wird zu deinem Rabatt. Dieser Kundenpreis gilt nur auf dieser Seite: Danach kostet das Archive wieder den normalen Preis, und dieses Angebot kommt nicht wieder.',

    # ===== downsell Collections + 200 Exclusives =====
    'VESPRO™ Collections + 200 exclusives | only on this page': 'VESPRO™ Kollektionen + 200 Exklusive | nur auf dieser Seite',
    'Hold on. Before you go, there is one last offer that only shows up': 'Moment. Bevor du gehst, gibt es ein letztes Angebot, das nur',
    'here': 'hier erscheint',
    'Fine, the VIP': 'Okay, der VIP Zugang',
    'can wait': 'kann warten',
    'We get it. But here is the thing: you can still take the collections missing from your order and the 200+ paintings we never show in our ads, for much less.':
        'Verstehen wir. Aber eins noch: Du kannst dir immer noch die Kollektionen holen, die in deiner Bestellung fehlen, und die 200+ Gemälde, die wir nie in unserer Werbung zeigen, für viel weniger.',
    'Done, your purchase is confirmed!': 'Fertig, dein Kauf ist bestätigt!',
    'Your collection is ready in the members area:': 'Deine Kollektion wartet im Mitgliederbereich:',
    '(log in with the email you used).': '(melde dich mit der E-Mail an, die du benutzt hast).',
    'The ones you are missing +': 'Die, die dir fehlen +',
    '200 exclusives': '200 Exklusive',
    'You get everything VESPRO™ has released that is not yours yet. The only thing left out is the collections still to come: those belong to VIP Access.':
        'Du bekommst alles, was VESPRO™ veröffentlicht hat und dir noch fehlt. Nur die kommenden Kollektionen sind nicht dabei: die gehören zum VIP Zugang.',
    'What you get': 'Das bekommst du',
    'Signature Collection:': 'Signature Collection:',
    '150 oil paintings, the main collection.': '150 Ölgemälde, die Hauptkollektion.',
    'Shadows:': 'Shadows:',
    'the black and white side of VESPRO™.': 'die schwarzweiße Seite von VESPRO™.',
    'Sporting:': 'Sporting:',
    'cars, speed and sport.': 'Autos, Geschwindigkeit und Sport.',
    'VESPRO Movies:': 'VESPRO Movies:',
    '80 scenes from films and series.': '80 Szenen aus Filmen und Serien.',
    '200+ exclusives:': '200+ Exklusive:',
    'the paintings that never show up on the site or in our ads.': 'die Gemälde, die nie auf der Seite oder in unserer Werbung auftauchen.',
    'GET THE COLLECTIONS': 'KOLLEKTIONEN HOLEN',
    'The collections + 200 exclusives': 'Die Kollektionen + 200 Exklusive',
    'Everything released so far, without VIP access to the next ones.': 'Alles bisher Erschienene, ohne VIP Zugang zu den nächsten.',
    'More than 600 oil paintings, all at once': 'Mehr als 600 Ölgemälde, alle auf einmal',
    'You keep your collection, plus every other one already released and the 200+ that stay off the site.':
        'Du behältst deine Kollektion, dazu jede andere bereits erschienene und die 200+, die nie auf die Seite kommen.',
    'Signature Collection: 150 paintings': 'Signature Collection: 150 Gemälde',
    'Shadows, in black and white': 'Shadows, in Schwarzweiß',
    'Sporting, sport and speed': 'Sporting, Sport und Geschwindigkeit',
    'VESPRO Movies: 80 scenes from films and series': 'VESPRO Movies: 80 Szenen aus Filmen und Serien',
    '200+ exclusives that never show up on the site': '200+ Exklusive, die nie auf der Seite auftauchen',
    'Phone and laptop, all in one place: your members area': 'Handy und Laptop, alles an einem Ort: dein Mitgliederbereich',
    'Bought separately, these collections cost': 'Einzeln gekauft kosten diese Kollektionen',
    'Pay once. No subscription, no monthly fee.': 'Einmal zahlen. Kein Abo, keine Monatsgebühr.',
    'GET THE COLLECTIONS + 200 EXCLUSIVES': 'KOLLEKTIONEN + 200 EXKLUSIVE HOLEN',
    'Why is it cheaper than the VIP?': 'Warum ist das günstiger als der VIP Zugang?',
    'Because the collections still to come are not included here. And if you know us, you know we do not do fake scarcity. This price only shows up now, after your purchase.':
        'Weil die kommenden Kollektionen hier nicht dabei sind. Und wer uns kennt, weiß: Wir machen keine falsche Verknappung. Dieser Preis erscheint nur jetzt, nach deinem Kauf.',
}

ATRIBUTOS = {
    'Customer price': 'Kundenpreis',
    'Exclusive wallpapers painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        'Exklusive Wallpaper in Impasto Ölmalerei für deinen Laptop und dein Handy. 4K, Sofort Download, Einmalzahlung.',
    'Turn your screen into a painting | VESPRO': 'Verwandle deinen Bildschirm in ein Gemälde | VESPRO',
    '75 wallpapers painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        '75 Wallpaper in Impasto Ölmalerei für deinen Laptop und dein Handy. 4K, Sofort Download, Einmalzahlung.',
    'Wallpapers inspired by cinema, painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        'Vom Kino inspirierte Wallpaper in Impasto Ölmalerei für deinen Laptop und dein Handy. 4K, Sofort Download, Einmalzahlung.',
    '80+ movie scenes painted in impasto oil for your laptop and phone. 4K, instant download, one-time payment.':
        '80+ Filmszenen in Impasto Ölmalerei für deinen Laptop und dein Handy. 4K, Sofort Download, Einmalzahlung.',
    'Impasto wallpaper preview for laptop': 'Vorschau Impasto Wallpaper für Laptop',
    'Impasto wallpaper preview for phone': 'Vorschau Impasto Wallpaper für Handy',
    'Monitor and laptop with the default wallpaper': 'Monitor und Laptop mit dem Standard Wallpaper',
    'The same monitor and laptop with a VESPRO impasto oil painting': 'Derselbe Monitor und Laptop mit einem VESPRO Impasto Ölgemälde',
    'Customer with Vespro wallpapers on three monitors': 'Kunde mit Vespro Wallpapern auf drei Monitoren',
    'Customer with a Vespro wallpaper on a laptop on the desk': 'Kunde mit einem Vespro Wallpaper auf dem Laptop am Schreibtisch',
    'Customer with the cat wallpaper on two monitors': 'Kunde mit dem Katzen Wallpaper auf zwei Monitoren',
    'Customer with a Vespro wallpaper on a two monitor setup': 'Kunde mit einem Vespro Wallpaper auf einem Setup mit zwei Monitoren',
    'Customer with a black and white Vespro wallpaper on a laptop': 'Kunde mit einem schwarzweißen Vespro Wallpaper auf dem Laptop',
    'Customer with a Vespro wallpaper on a laptop desktop': 'Kunde mit einem Vespro Wallpaper auf dem Laptop Desktop',
    'Customer with a Vespro wallpaper on a tablet': 'Kunde mit einem Vespro Wallpaper auf dem Tablet',
    'WhatsApp conversation: a customer shares a photo of their laptop with the wallpaper and says they love it':
        'WhatsApp Chat: ein Kunde teilt ein Foto seines Laptops mit dem Wallpaper und sagt, dass er es liebt',
    'Instagram conversation: a customer bought all the collections and shows a slideshow that switches every 30 minutes':
        'Instagram Chat: ein Kunde hat alle Kollektionen gekauft und zeigt eine Diashow, die alle 30 Minuten wechselt',
    'Instagram conversation: a customer shares a video of their new wallpaper and says it looks amazing':
        'Instagram Chat: ein Kunde teilt ein Video seines neuen Wallpapers und sagt, dass es fantastisch aussieht',
    'Instagram conversation: a customer shares a multi-monitor setup and says the result is insane':
        'Instagram Chat: ein Kunde teilt sein Setup mit mehreren Monitoren und sagt, das Ergebnis ist der Wahnsinn',
    'WhatsApp conversation: a customer says their PC looks much better and praises the wallpapers':
        'WhatsApp Chat: ein Kunde sagt, sein PC sieht viel besser aus, und lobt die Wallpaper',
    'Instagram conversation: a customer bought today and shares the wallpaper on a laptop':
        'Instagram Chat: ein Kunde hat heute gekauft und teilt das Wallpaper auf dem Laptop',
    'Instagram conversation: a customer shares their setup and calls it the best wallpaper ever':
        'Instagram Chat: ein Kunde teilt sein Setup und nennt es das beste Wallpaper überhaupt',
    'Close': 'Schließen',
    'VESPRO, back to top': 'VESPRO, nach oben',
    'VESPRO Complete Archive': 'VESPRO Complete Archive',
    'How the discount works': 'So funktioniert der Rabatt',
    'Some artworks from the Complete Archive': 'Einige Kunstwerke aus dem Complete Archive',
    'Customer setup photos': 'Fotos von Kunden Setups',
    'Customer with VESPRO wallpapers on three monitors': 'Kunde mit VESPRO Wallpapern auf drei Monitoren',
    'Customer with a VESPRO wallpaper on a two monitor setup': 'Kunde mit einem VESPRO Wallpaper auf einem Setup mit zwei Monitoren',
    'VESPRO collections + 200 exclusives': 'VESPRO Kollektionen + 200 Exklusive',
    'Some artworks from the collections': 'Einige Kunstwerke aus den Kollektionen',
}

# textos que ficam iguais (marca, nomes de aparelho, endereço)
MANTER = {'VESPRO', 'iPad', 'members.vesprowallpapers.com', 'Ultrawide 21:9', 'Ultrawide', '#060a10'}
