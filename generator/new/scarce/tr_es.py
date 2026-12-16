"""es text for the page "What Makes Good Money?" (new/scarce/page.py)."""

TR = {
    'What Makes Good Money?':
        '¿Qué hace que el dinero sea bueno?',
    'Money':
        'Dinero',
    'Only 21 Million':
        'Solo 21 millones',
    'The Money Test':
        'El test del dinero',
    'People have used shells, salt and even giant stones as money. Which things work best? Put a tick (✓) in a box for YES, or a cross (X) for NO.':
        'La gente ha usado conchas, sal y hasta piedras gigantes como dinero. ¿Qué funciona mejor? Pon una marca (✓) en la casilla para SÍ o una cruz (X) para NO.',
    'Hard to make more':
        'Difícil hacer más',
    'Lasts a long time':
        'Dura mucho tiempo',
    'Quick to send far away':
        'Rápido de enviar lejos',
    'Splits into small bits':
        'Se divide en trocitos',
    'Apples':
        'Manzanas',
    'Sand':
        'Arena',
    'Seashells':
        'Conchas',
    'Gold':
        'Oro',
    'Paper stickers anyone can print':
        'Pegatinas de papel que cualquiera puede imprimir',
    'Bitcoin':
        'Bitcoin',
    'trees grow more every year, apples go rotten, they are heavy to send, and cut pieces go brown':
        'los árboles dan más cada año, las manzanas se pudren, pesan para enviarlas y los trozos cortados se ponen marrones',
    'it lasts and splits into tiny grains, but beaches are full of it, so anyone can get more':
        'dura y se divide en granitos, pero las playas están llenas de arena, así que cualquiera puede conseguir más',
    'they last, but the sea keeps washing up more, and a broken shell is just broken':
        'duran, pero el mar no para de traer más, y una concha rota solo está rota',
    'hard to dig up and it never rusts, but it is heavy to send far and hard to cut into exact tiny bits':
        'cuesta mucho sacarlo de la tierra y nunca se oxida, pero pesa mucho para enviarlo lejos y es difícil cortarlo en trocitos exactos',
    'anyone can print more, paper tears and fades, and a cut sticker is just a ruined sticker':
        'cualquiera puede imprimir más, el papel se rompe y se destiñe, y una pegatina cortada es una pegatina estropeada',
    'only 21 million ever, kept on thousands of computers, sent around the world in minutes, and splits into 100,000,000 sats':
        'solo habrá 21 millones, se guarda en miles de computadoras, se envía por todo el mundo en minutos y se divide en 100.000.000 sats',
    '19,500,000':
        '19.500.000',
    'a) 21,000,000 x 100,000,000 = 2,100,000,000,000,000 sats  b) 21,000,000 - 19,500,000 = 1,500,000 bitcoin  c) 1,500,000 x 100,000,000 = 150,000,000,000,000 sats':
        'a) 21.000.000 x 100.000.000 = 2.100.000.000.000.000 sats  b) 21.000.000 - 19.500.000 = 1.500.000 bitcoins  c) 1.500.000 x 100.000.000 = 150.000.000.000.000 sats',
    "Lightning Lion's class earns golden stickers for being kind. Everyone loves them, because they are hard to get. Then Craig the trickster rat finds the sticker printer and prints 10,000 more!":
        'En la clase de Lightning Lion se ganan pegatinas doradas por ser amables. A todos les encantan, porque son difíciles de conseguir. ¡Pero entonces Craig, la rata tramposa, encuentra la impresora de pegatinas e imprime 10.000 más!',
    'If anyone could print more golden stickers, would they still be special? Why?':
        'Si cualquiera pudiera imprimir más pegatinas doradas, ¿seguirían siendo especiales? ¿Por qué?',
    'Bitcoin is different: there will only ever be 21 million bitcoin, and nobody can print more, not even Satoshi! Thousands of computers all over the world check the rules.':
        'Bitcoin es diferente: nunca habrá más de 21 millones de bitcoins, y nadie puede imprimir más, ¡ni siquiera Satoshi! Miles de computadoras de todo el mundo comprueban las reglas.',
    'a) 1 bitcoin = 100,000,000 sats. How many sats will there ever be? (21,000,000 x 100,000,000)':
        'a) 1 bitcoin = 100.000.000 sats. ¿Cuántos sats habrá en total? (21.000.000 x 100.000.000)',
    'b) Imagine {} bitcoin have been found so far. How many are still left to find?':
        'b) Imagina que ya se han encontrado {} bitcoins. ¿Cuántos quedan por encontrar?',
    'c) How many sats are in the bitcoin still left to find?':
        'c) ¿Cuántos sats son los bitcoins que quedan por encontrar?',
    'If you were stuck on a desert island, what would you use as money? Which boxes of the Money Test would it tick?':
        'Si estuvieras en una isla desierta, ¿qué usarías como dinero? ¿Qué casillas del test del dinero marcaría?',
    '1) The boxes in order: hard to make more / lasts a long time / quick to send far / splits into small bits. ':
        '1) Las casillas en orden: difícil de hacer más / dura mucho tiempo / rápido de enviar lejos / se divide en trocitos. ',
    'Some boxes are tricky: if you can explain a different answer, that counts too. The reasons matter most!':
        'Algunas casillas son difíciles: si puedes explicar otra respuesta, también vale. ¡Lo que más importa son los motivos!',
    '  2) Any honest answer is good! If anyone can print more, they stop being special.  ':
        '  2) ¡Cualquier respuesta sincera vale! Si cualquiera puede imprimir más, dejan de ser especiales.  ',
}

# yes/no words and the unit labels are code, so no bare 'no'/'yes'/'sats' keys can clash with other pages
SRC = [
    ('SCARCE_YN = ("no", "yes")', 'SCARCE_YN = ("no", "sí")'),
    ('SCARCE_UNITS = ("sats", "bitcoin", "sats")', 'SCARCE_UNITS = ("sats", "bitcoins", "sats")'),
]
