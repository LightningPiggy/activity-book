"""de text for the page "What Makes Good Money?" (new/scarce/page.py)."""

TR = {
    'What Makes Good Money?':
        'Was ist gutes Geld?',
    'Money':
        'Geld',
    'Only 21 Million':
        'Nur 21 Millionen',
    'The Money Test':
        'Der Geld-Test',
    'People have used shells, salt and even giant stones as money. Which things work best? Put a tick (✓) in a box for YES, or a cross (X) for NO.':
        'Menschen haben schon Muscheln, Salz und sogar riesige Steine als Geld benutzt. Was klappt am besten? Mach einen Haken (✓) für JA oder ein Kreuz (X) für NEIN.',
    'Hard to make more':
        'Schwer zu vermehren',
    'Lasts a long time':
        'Hält sehr lange',
    'Quick to send far away':
        'Schnell weit weg zu schicken',
    'Splits into small bits':
        'Lässt sich fein teilen',
    'Apples':
        'Äpfel',
    'Sand':
        'Sand',
    'Seashells':
        'Muscheln',
    'Gold':
        'Gold',
    'Paper stickers anyone can print':
        'Papier-Sticker, die jeder drucken kann',
    'Bitcoin':
        'Bitcoin',
    'trees grow more every year, apples go rotten, they are heavy to send, and cut pieces go brown':
        'Bäume tragen jedes Jahr neue, Äpfel verfaulen, sie sind schwer zu verschicken, und Apfelstücke werden braun',
    'it lasts and splits into tiny grains, but beaches are full of it, so anyone can get more':
        'Sand hält und lässt sich in winzige Körner teilen, aber Strände sind voll davon, also kann jeder mehr holen',
    'they last, but the sea keeps washing up more, and a broken shell is just broken':
        'sie halten, aber das Meer spült immer neue an, und eine zerbrochene Muschel ist einfach kaputt',
    'hard to dig up and it never rusts, but it is heavy to send far and hard to cut into exact tiny bits':
        'schwer auszugraben und rostet nie, aber es ist mühsam, Gold weit zu verschicken, und schwer, es in genaue winzige Stücke zu teilen',
    'anyone can print more, paper tears and fades, and a cut sticker is just a ruined sticker':
        'jeder kann mehr drucken, Papier reißt und verblasst, und ein zerschnittener Sticker ist einfach kaputt',
    'only 21 million ever, kept on thousands of computers, sent around the world in minutes, and splits into 100,000,000 sats':
        'nur 21 Millionen, für immer, gespeichert auf Tausenden Computern, in Minuten um die ganze Welt geschickt, und teilbar in 100.000.000 Sats',
    '19,500,000':
        '19.500.000',
    'a) 21,000,000 x 100,000,000 = 2,100,000,000,000,000 sats  b) 21,000,000 - 19,500,000 = 1,500,000 bitcoin  c) 1,500,000 x 100,000,000 = 150,000,000,000,000 sats':
        'a) 21.000.000 x 100.000.000 = 2.100.000.000.000.000 Sats  b) 21.000.000 - 19.500.000 = 1.500.000 Bitcoin  c) 1.500.000 x 100.000.000 = 150.000.000.000.000 Sats',
    "Lightning Lion's class earns golden stickers for being kind. Everyone loves them, because they are hard to get. Then Craig the trickster rat finds the sticker printer and prints 10,000 more!":
        'Die Klasse von Lightning Lion bekommt goldene Sticker fürs Nettsein. Alle lieben sie, weil sie selten sind. Dann findet Craig, die Schwindler-Ratte, den Sticker-Drucker und druckt 10.000 Stück mehr!',
    'If anyone could print more golden stickers, would they still be special? Why?':
        'Wenn jeder mehr goldene Sticker drucken könnte, wären sie dann noch etwas Besonderes? Warum?',
    'Bitcoin is different: there will only ever be 21 million bitcoin, and nobody can print more, not even Satoshi! Thousands of computers all over the world check the rules.':
        'Bitcoin ist anders: Es wird nie mehr als 21 Millionen Bitcoin geben, und niemand kann mehr drucken, nicht einmal Satoshi! Tausende Computer auf der ganzen Welt prüfen die Regeln.',
    'a) 1 bitcoin = 100,000,000 sats. How many sats will there ever be? (21,000,000 x 100,000,000)':
        'a) 1 Bitcoin = 100.000.000 Sats. Wie viele Sats wird es insgesamt geben? (21.000.000 x 100.000.000)',
    'b) Imagine {} bitcoin have been found so far. How many are still left to find?':
        'b) Stell dir vor, bisher wurden {} Bitcoin gefunden. Wie viele sind noch zu finden?',
    'c) How many sats are in the bitcoin still left to find?':
        'c) Wie viele Sats stecken in den Bitcoin, die noch zu finden sind?',
    'If you were stuck on a desert island, what would you use as money? Which boxes of the Money Test would it tick?':
        'Stell dir vor, du sitzt auf einer einsamen Insel fest: Was würdest du als Geld benutzen? Bei welchen Kästchen im Geld-Test bekäme es einen Haken?',
    '1) The boxes in order: hard to make more / lasts a long time / quick to send far / splits into small bits. ':
        '1) Die Kästchen der Reihe nach: schwer zu vermehren / hält sehr lange / schnell weit weg zu schicken / lässt sich fein teilen. ',
    'Some boxes are tricky: if you can explain a different answer, that counts too. The reasons matter most!':
        'Manche Kästchen sind knifflig: Wenn du eine andere Antwort erklären kannst, zählt sie auch. Die Gründe sind das Wichtigste!',
    '  2) Any honest answer is good! If anyone can print more, they stop being special.  ':
        '  2) Jede ehrliche Antwort ist gut! Wenn jeder mehr drucken kann, sind sie nichts Besonderes mehr.  ',
}

# yes/no words and the unit labels are code, so no bare 'no'/'yes'/'sats' keys can clash with other pages
SRC = [
    ('SCARCE_YN = ("no", "yes")', 'SCARCE_YN = ("nein", "ja")'),
    ('SCARCE_UNITS = ("sats", "bitcoin", "sats")', 'SCARCE_UNITS = ("Sats", "Bitcoin", "Sats")'),
]
