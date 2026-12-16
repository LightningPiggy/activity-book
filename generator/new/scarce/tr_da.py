"""da text for the page "What Makes Good Money?" (new/scarce/page.py)."""

TR = {
    'What Makes Good Money?':
        'Hvad er gode penge?',
    'Money':
        'Penge',
    'Only 21 Million':
        'Kun 21 millioner',
    'The Money Test':
        'Pengetesten',
    'People have used shells, salt and even giant stones as money. Which things work best? Put a tick (✓) in a box for YES, or a cross (X) for NO.':
        'Folk har brugt skaller, salt og endda kæmpestore sten som penge. Hvad virker bedst? Sæt et flueben (✓) i en boks for JA eller et kryds (X) for NEJ.',
    'Hard to make more':
        'Svært at lave mere af',
    'Lasts a long time':
        'Holder længe',
    'Quick to send far away':
        'Hurtig at sende langt væk',
    'Splits into small bits':
        'Kan deles i små bidder',
    'Apples':
        'Æbler',
    'Sand':
        'Sand',
    'Seashells':
        'Muslingeskaller',
    'Gold':
        'Guld',
    'Paper stickers anyone can print':
        'Klistermærker af papir, som alle kan printe',
    'Bitcoin':
        'Bitcoin',
    'trees grow more every year, apples go rotten, they are heavy to send, and cut pieces go brown':
        'træerne giver nye hvert år, æbler rådner, de er tunge at sende, og skårne stykker bliver brune',
    'it lasts and splits into tiny grains, but beaches are full of it, so anyone can get more':
        'det holder og kan deles i bittesmå korn, men strandene er fulde af det, så alle kan få mere',
    'they last, but the sea keeps washing up more, and a broken shell is just broken':
        'de holder, men havet skyller hele tiden flere op, og en knækket skal er bare knækket',
    'hard to dig up and it never rusts, but it is heavy to send far and hard to cut into exact tiny bits':
        'svært at grave op, og det ruster aldrig, men det er tungt at sende langt og svært at skære i præcise små stykker',
    'anyone can print more, paper tears and fades, and a cut sticker is just a ruined sticker':
        'alle kan printe flere, papir går i stykker og falmer, og et klippet klistermærke er bare ødelagt',
    'only 21 million ever, kept on thousands of computers, sent around the world in minutes, and splits into 100,000,000 sats':
        'kun 21 millioner nogensinde, gemt på tusindvis af computere, sendt jorden rundt på få minutter, og kan deles i 100.000.000 sats',
    '19,500,000':
        '19.500.000',
    'a) 21,000,000 x 100,000,000 = 2,100,000,000,000,000 sats  b) 21,000,000 - 19,500,000 = 1,500,000 bitcoin  c) 1,500,000 x 100,000,000 = 150,000,000,000,000 sats':
        'a) 21.000.000 x 100.000.000 = 2.100.000.000.000.000 sats  b) 21.000.000 - 19.500.000 = 1.500.000 bitcoin  c) 1.500.000 x 100.000.000 = 150.000.000.000.000 sats',
    "Lightning Lion's class earns golden stickers for being kind. Everyone loves them, because they are hard to get. Then Craig the trickster rat finds the sticker printer and prints 10,000 more!":
        'Lightning Lions klasse får guldklistermærker, når de er søde ved hinanden. Alle elsker dem, fordi de er svære at få. Men så finder Craig, den snu rotte, klistermærkeprinteren og printer 10.000 flere!',
    'If anyone could print more golden stickers, would they still be special? Why?':
        'Hvis alle kunne printe flere guldklistermærker, ville de så stadig være noget særligt? Hvorfor?',
    'Bitcoin is different: there will only ever be 21 million bitcoin, and nobody can print more, not even Satoshi! Thousands of computers all over the world check the rules.':
        'Bitcoin er anderledes: Der vil aldrig findes mere end 21 millioner bitcoin, og ingen kan printe flere, ikke engang Satoshi! Tusindvis af computere over hele verden tjekker reglerne.',
    'a) 1 bitcoin = 100,000,000 sats. How many sats will there ever be? (21,000,000 x 100,000,000)':
        'a) 1 bitcoin = 100.000.000 sats. Hvor mange sats vil der i alt nogensinde være? (21.000.000 x 100.000.000)',
    'b) Imagine {} bitcoin have been found so far. How many are still left to find?':
        'b) Forestil dig, at {} bitcoin er fundet indtil nu. Hvor mange mangler der stadig at blive fundet?',
    'c) How many sats are in the bitcoin still left to find?':
        'c) Hvor mange sats er de bitcoin, der mangler at blive fundet?',
    'If you were stuck on a desert island, what would you use as money? Which boxes of the Money Test would it tick?':
        'Hvis du var strandet på en øde ø, hvad ville du så bruge som penge? Hvilke bokse i Pengetesten ville det få flueben i?',
    '1) The boxes in order: hard to make more / lasts a long time / quick to send far / splits into small bits. ':
        '1) Boksene i rækkefølge: svær at lave mere af / holder længe / hurtig at sende langt / kan deles i små bidder. ',
    'Some boxes are tricky: if you can explain a different answer, that counts too. The reasons matter most!':
        'Nogle bokse er svære: Hvis du kan forklare et andet svar, tæller det også. Det er grundene, der betyder mest!',
    '  2) Any honest answer is good! If anyone can print more, they stop being special.  ':
        '  2) Alle ærlige svar er gode! Hvis alle kan printe flere, er de ikke noget særligt længere.  ',
}

# yes/no words and the unit labels are code, so no bare 'no'/'yes'/'sats' keys can clash with other pages
SRC = [
    ('SCARCE_YN = ("no", "yes")', 'SCARCE_YN = ("nej", "ja")'),
    ('SCARCE_UNITS = ("sats", "bitcoin", "sats")', 'SCARCE_UNITS = ("sats", "bitcoin", "sats")'),
]
