"""Spanish text for the Lightning Piggy book.

TR maps each English string in book.py to its Spanish text. SRC lists bits of book.py code
(f-strings, word lists, puzzle words) that are replaced as code. build_lang.py applies both:
    ./venv/bin/python build_lang.py es"""

TR = {
    'TALK ABOUT IT AT HOME':
        'HABLA DE ESTO EN CASA',
    'Answers (part 4)':
        'Respuestas (parte 4)',
    'The White Rabbit':
        'El Conejo Blanco',
    'Age 6+':
        '+6 años',
    'Age 9+':
        '+9 años',
    'Age 12+':
        '+12 años',
    'Lightning Piggy · Colour, Puzzle & Learn Book':
        'Lightning Piggy · Colorea, resuelve y aprende',
    'Colour, Puzzle & Learn Book':
        'Colorea, resuelve y aprende',
    'Colouring pages · Mazes · Word searches · Sats maths':
        'Dibujos · Laberintos · Sopas de letras · Cuentas con sats',
    'Secret codes · Sudoku · A treasure map · and more!':
        'Códigos secretos · Sudoku · Un mapa del tesoro · ¡y mucho más!',
    'For smart savers aged 6-14':
        'Para ahorradores listos de 6 a 14 años',
    'Starring the heroes of lightningpiggy.com':
        'Con los héroes de lightningpiggy.com',
    'This book belongs to...':
        'Este libro es de...',
    'Hello, hero!':
        '¡Hola, héroe!',
    'My nym:':
        'Mi nym:',
    'My favourite hero:':
        'Mi héroe favorito:',
    'A nym is a made-up name for the internet: no real name needed!':
        'Un nym es un nombre inventado para internet, ¡no tu nombre real!',
    'Nym idea: colour + animal + lucky number, like PinkPanther21.':
        'Idea de nym: color + animal + número de la suerte, como PanteraRosa21.',
    'Keep your real name, school, address and birthday out of it.':
        'No pongas tu nombre real, tu escuela, tu dirección ni tu cumpleaños.',
    'What is Lightning Piggy?':
        '¿Qué es Lightning Piggy?',
    'Lightning Piggy is a real piggy bank for the digital age! It is a little screen that shows how many sats you have saved. Sats are tiny pieces of a bitcoin, and you can earn them from pocket money, homework and chores. Lightning Piggy is open source: it is built by friendly volunteers, and families can even build their own one together.':
        '¡Lightning Piggy es una alcancía de verdad para la era digital! Es una pantallita que muestra cuántos sats has ahorrado. Los sats son trocitos diminutos de un bitcoin, y puedes ganarlos con tu dinero de bolsillo, los deberes y las tareas de casa. Lightning Piggy es de código abierto: lo hacen voluntarios muy amables, y las familias pueden incluso construir el suyo juntas.',
    'How to use this book':
        'Cómo usar este libro',
    'Colour the heroes, solve the puzzles and learn about saving. Every puzzle shows how tricky it is:':
        'Colorea a los héroes, resuelve los retos y aprende a ahorrar. Cada reto muestra lo difícil que es:',
    'Easy-peasy: great for ages 6 and up':
        'Facilísimo: ideal desde los 6 años',
    'Getting tricky: great for ages 9 and up':
        'Un poco difícil: ideal desde los 9 años',
    'Brain-buster: great for ages 12 and up':
        'Reto de genios: ideal desde los 12 años',
    "Younger heroes can team up with a big brother, sister or grown-up for the harder ones. The answers are at the back of the book... but no peeking until you've tried!":
        'Los héroes más pequeños pueden pedir ayuda a un hermano mayor o a un adulto con los retos difíciles. Las respuestas están al final del libro... ¡pero no las mires hasta haberlo intentado!',
    'Draw your Lightning hero avatar!':
        '¡Dibuja tu avatar de héroe Lightning!',
    'Online, cypherpunks use a cartoon avatar, not a photo of their face.':
        'En internet, los cypherpunks usan un avatar dibujado, no una foto de su cara.',
    'Lightning Piggy was born on a huge, crowded farm. He and his family were packed in tight, with no room to run and play, and they were never free.':
        'Lightning Piggy nació en una granja enorme y abarrotada. Él y su familia vivían muy apretados, sin espacio para correr y jugar, y nunca eran libres.',
    'One night, as a truck carried him away, a massive thunderstorm rolled in. CRACK! Lightning struck the truck! The little pig ran free, and the farmer chased him into a dark forest.':
        'Una noche, mientras un camión se lo llevaba, llegó una tormenta enorme. ¡CRAC! ¡Un rayo cayó sobre el camión! El cerdito escapó, y el granjero lo persiguió hasta un bosque oscuro.',
    'To escape, he dived down a rabbit hole. He heard voices outside, so he kept on running, deeper and deeper. It turned out the hole was very deep indeed!':
        'Para escapar, se metió en una madriguera de conejo. Oyó voces fuera, así que siguió corriendo, cada vez más hondo. ¡La madriguera era profundísima!',
    'Down in the dark he saw a floating figure: a space cat called Hodlnaut! Hodlnaut gave him a headlight in the shape of a lightning bolt, so that he could find the way.':
        'Abajo, en la oscuridad, vio una figura flotando: ¡un gato espacial llamado Hodlnaut! Hodlnaut le dio una linterna frontal con forma de rayo para que pudiera encontrar el camino.',
    'Next he met a golden monkey called Schifty, who tried to swap the light for a dumb lump of rock. The piggy politely said "No, thank you!" and Schifty swung away on the tree roots.':
        'Luego conoció a un mono dorado llamado Schifty, que quiso cambiarle la luz por una tonta piedra. El cerdito dijo con educación: «¡No, gracias!», y Schifty se fue columpiándose por las raíces.',
    'Lost, hungry and scared, the piggy met a rat called Craig. Craig sent him the wrong way: straight towards a nest of killer ants! Uh-oh!':
        'Perdido, hambriento y asustado, el cerdito conoció a una rata llamada Craig. Craig lo mandó por el camino equivocado: ¡directo a un nido de hormigas asesinas! ¡Oh, no!',
    'Luckily, an orange-eyed white rabbit who knew the hole well jumped to the rescue. She gave the piggy a map with a route to the secret Chamber of Answers.':
        'Por suerte, un conejo blanco de ojos naranjas, que conocía muy bien la madriguera, saltó al rescate. Le dio al cerdito un mapa con el camino a la secreta Cámara de las Respuestas.',
    'Following the map, he found the Chamber of Answers, where two cypherpunks, Satoshi the owl and Hal the panther, were busy writing code.':
        'Siguiendo el mapa, encontró la Cámara de las Respuestas, donde dos cypherpunks, el búho Satoshi y la pantera Hal, estaban muy ocupados escribiendo código.',
    "They gave Lightning Piggy a brightly coloured songbird called Torogoz, to lead him out to a new world, where everyone is free to live their lives and save for their family's future.":
        'Le dieron a Lightning Piggy un pájaro cantor de colores vivos llamado Torogoz, para guiarlo hacia un mundo nuevo, donde todos son libres de vivir su vida y ahorrar para el futuro de su familia.',
    "Lightning Piggy's Origin Story":
        'La historia de Lightning Piggy',
    ' (part 1)':
        ' (parte 1)',
    ' (part 2)':
        ' (parte 2)',
    'Once upon a time...':
        'Había una vez...',
    'The Beginning :)':
        'El principio :)',
    'Read the original story at lightningpiggy.com/about/origin-story':
        'Lee la historia original en lightningpiggy.com/about/origin-story',
    'Meet the Lightning Heroes':
        'Conoce a los héroes Lightning',
    "Who's who":
        'Quién es quién',
    'The Origin Story crew':
        'El equipo de la historia',
    'The Lightning Family':
        'La familia Lightning',
    'Friends of the Piggy':
        'Amigos de Piggy',
    'Piggy Love':
        'Piggy Love',
    'White Rabbit':
        'Conejo Blanco',
    'Every hero has a lightning bolt and a sign that says 21,000 sats. You can pick any of them to show on the screen of a real Lightning Piggy! (Kiki, Rufus, Toby and Ubel Owl come from our friends at Ubel Owl Studios.)':
        'Cada héroe tiene un rayo y un cartel que dice 21.000 sats. ¡Puedes elegir a cualquiera para la pantalla de un Lightning Piggy de verdad! (Kiki, Rufus, Toby y Ubel Owl vienen de nuestros amigos de Ubel Owl Studios.)',
    'Spot the odd one out: one hero in the Origin Story crew is a bit of a trickster. Who is it, and what did he do? (Hint: read part 2 of the story.)':
        'Busca al tramposo: uno de los personajes de la historia es un poco pillo. ¿Quién es y qué hizo? (Pista: lee la parte 2 de la historia.)',
    'Colouring page':
        'Para colorear',
    'colour guide':
        'guía de color',
    'Dot-to-dot Piggy':
        'Piggy punto a punto',
    'Join the dots':
        'Une los puntos',
    'Start at 1 and join the dots in order to find our hero. Then colour him in!':
        'Empieza en el 1 y une los puntos en orden para descubrir a nuestro héroe. ¡Luego coloréalo!',
    'Maze':
        'Laberinto',
    'Chamber of Answers':
        'Cámara de las Respuestas',
    "Don't listen to Craig:":
        'No le hagas caso a Craig:',
    "there's only ONE way through!":
        '¡solo hay UN camino!',
    'Match the Shadows':
        'Une las sombras',
    'Matching':
        'Parejas',
    'Each hero has lost their shadow! Draw a line from each hero to the shadow that matches.':
        '¡Los héroes han perdido su sombra! Traza una línea de cada héroe a su sombra.',
    'Word search':
        'Sopa de letras',
    'CRACK! Lightning strikes the truck and the piggy runs free.':
        '¡CRAC! Un rayo cae sobre el camión y el cerdito escapa.',
    'The piggy dives down a very deep rabbit hole.':
        'El cerdito se mete en una madriguera muy profunda.',
    'Hodlnaut the space cat gives him a lightning-bolt headlight.':
        'El gato espacial Hodlnaut le da una linterna con forma de rayo.',
    'Craig the rat sends him the wrong way, towards the killer ants.':
        'La rata Craig lo manda hacia las hormigas asesinas.',
    'The white rabbit gives him a map to the Chamber of Answers.':
        'El Conejo Blanco le da un mapa hacia la Cámara de las Respuestas.',
    'Torogoz leads him out to a new, free world.':
        'Torogoz lo guía hacia un mundo nuevo y libre.',
    'Put the Story in Order':
        'Ordena la historia',
    'Story time':
        'Hora del cuento',
    'Oh no, the story got mixed up! Write 1 to 6 in the boxes to put the pictures in the right order. Need help? Read the story at the start of the book.':
        '¡Oh, no, la historia se ha desordenado! Escribe del 1 al 6 en las casillas para ordenar los dibujos. ¿Necesitas ayuda? Lee la historia al principio del libro.',
    'small tree':
        'arbolito',
    'Spot the 7 Differences':
        'Encuentra las 7 diferencias',
    'Look closely':
        'Mira bien',
    "These two pictures look the same... but they're not! Find 7 differences in the bottom picture and circle them.":
        'Estos dos dibujos parecen iguales... ¡pero no lo son! Encuentra 7 diferencias en el dibujo de abajo y rodéalas.',
    'Count & Find':
        'Busca y cuenta',
    'Counting':
        'Contar',
    'Lightning Piggy dropped his things everywhere! Count each kind and write the number in the box.':
        '¡A Lightning Piggy se le han caído sus cosas por todas partes! Cuenta cada tipo y escribe el número en la casilla.',
    'Hero Sudoku':
        'Sudoku de héroes',
    'Logic puzzle':
        'Lógica',
    'Every row, every column and every thick-lined box must have each hero exactly once. Draw the missing heroes, or just write their first letter.':
        'Cada fila, cada columna y cada recuadro grueso debe tener a cada héroe una sola vez. Dibuja los héroes que faltan o escribe su inicial.',
    'Warm-up: 4 x 4':
        'Fácil: 4 x 4',
    'Uses only Piggy, Hodlnaut, the White Rabbit and Satoshi.\n\nTip: look for a row or column that is missing just one hero!':
        'Usa solo a Piggy, Hodlnaut, el Conejo Blanco y Satoshi.\n\nTruco: ¡busca una fila o columna a la que solo le falte un héroe!',
    'Challenge: 6 x 6':
        'Desafío: 6 x 6',
    'Uses all six heroes. The thick boxes are 2 rows tall and 3 columns wide.':
        'Usa a los seis héroes. Los recuadros gruesos tienen 2 filas de alto y 3 columnas de ancho.',
    'Sats Maths: Count & Add':
        'Matemáticas con sats: cuenta y suma',
    'Maths':
        'Matemáticas',
    'A sat is a tiny piece of a bitcoin. On this page, each coin is worth 1 sat.':
        'Un sat es un trocito diminuto de un bitcoin. En esta página, cada moneda vale 1 sat.',
    '1. How many sats in each piggy bank?':
        '1. ¿Cuántos sats hay en cada alcancía?',
    '2. Story sums':
        '2. Problemas',
    'Lightning Piggy has 5 sats. Hodlnaut gives him 3 more. How many sats does he have now?':
        'Lightning Piggy tiene 5 sats. Hodlnaut le da 3 más. ¿Cuántos sats tiene ahora?',
    'The White Rabbit had 9 sats. She spent 4 sats on a carrot. How many sats are left?':
        'El Conejo Blanco tenía 9 sats. Gastó 4 sats en una zanahoria. ¿Cuántos sats le quedan?',
    'Torogoz saves 2 sats every day. How many sats has she saved after 5 days?':
        'Torogoz ahorra 2 sats cada día. ¿Cuántos sats ha ahorrado después de 5 días?',
    'Lightning Dino found 10 sats and shared them equally with Lightning Lion. How many sats did each one get?':
        'Lightning Dino encontró 10 sats y los repartió a partes iguales con Lightning Lion. ¿Cuántos sats recibió cada uno?',
    'Tidy your room':
        'Ordenar tu cuarto',
    'Feed the cat':
        'Dar de comer al gato',
    'Do your homework':
        'Hacer los deberes',
    'Wash the dishes':
        'Lavar los platos',
    'Sats Maths: Chores for Sats':
        'Matemáticas con sats: tareas por sats',
    "Lots of families use Lightning Piggy to pay sats for helping at home. Here is the Lightning Piggy family's chore list:":
        'Muchas familias usan Lightning Piggy para pagar sats por ayudar en casa. Esta es la lista de tareas de la familia Lightning Piggy:',
    'Chore':
        'Tarea',
    'Reward':
        'Premio',
    'a) Lightning Piggy tidied his room and fed the cat. How many sats did he earn?':
        'a) Lightning Piggy ordenó su cuarto y dio de comer al gato. ¿Cuántos sats ganó?',
    'b) Lightning Penguin did her homework 3 times this week. How many sats is that?':
        'b) Lightning Penguin hizo los deberes 3 veces esta semana. ¿Cuántos sats son?',
    'c) Lightning Lion wants a book that costs 400 sats. He has 150 sats. How many more does he need?':
        'c) Lightning Lion quiere un libro que cuesta 400 sats. Tiene 150 sats. ¿Cuántos le faltan?',
    'd) The White Rabbit washed the dishes every day for a whole week. How many sats did she earn?':
        'd) El Conejo Blanco lavó los platos todos los días durante una semana entera. ¿Cuántos sats ganó?',
    'e) Which earns more: tidying your room 2 times, or feeding the cat 5 times? Explain!':
        'e) ¿Qué da más: ordenar tu cuarto 2 veces o dar de comer al gato 5 veces? ¡Explícalo!',
    'f) Hodlnaut earned 240 sats and saved half of them. How many sats did Hodlnaut save?':
        'f) Hodlnaut ganó 240 sats y ahorró la mitad. ¿Cuántos sats ahorró Hodlnaut?',
    'Sats Maths: Big Numbers':
        'Matemáticas con sats: números grandes',
    "Bitcoin can be split into 100,000,000 tiny pieces called sats (short for satoshis, named after Bitcoin's mysterious creator, who used the nym Satoshi Nakamoto).":
        'Un bitcoin se puede dividir en 100.000.000 de trocitos llamados sats (abreviatura de satoshis, por el misterioso creador de Bitcoin, que usaba el nym Satoshi Nakamoto).',
    '1 bitcoin = 100,000,000 sats':
        '1 bitcoin = 100.000.000 sats',
    'a) How many sats are in half a bitcoin (0.5 BTC)?':
        'a) ¿Cuántos sats hay en medio bitcoin (0,5 BTC)?',
    'b) How many sats are in 0.001 BTC?':
        'b) ¿Cuántos sats hay en 0,001 BTC?',
    "c) Every hero's sign says 21,000 sats. If 10 heroes put their sats together, how many sats is that? How much is it in BTC?":
        'c) El cartel de cada héroe dice 21.000 sats. Si 10 héroes juntan sus sats, ¿cuántos sats son? ¿Y cuánto es en BTC?',
    'd) Lightning Llama saves 1,500 sats every week. How many weeks until she has 21,000 sats?':
        'd) Lightning Llama ahorra 1.500 sats cada semana. ¿Cuántas semanas tarda en tener 21.000 sats?',
    'e) Lightning Piggy gets 2,500 sats of pocket money and saves 20% of it. How many sats does he save?':
        'e) Lightning Piggy recibe 2.500 sats de dinero de bolsillo y ahorra el 20 %. ¿Cuántos sats ahorra?',
    'f) Imagine sending sats costs 1 sat for every 1,000 sats you send. What would it cost to send 21,000 sats?':
        'f) Imagina que enviar sats cuesta 1 sat por cada 1.000 sats que envías. ¿Cuánto costaría enviar 21.000 sats?',
    'g) Only 21,000,000 bitcoin will ever exist. If they were shared equally between 8,000,000,000 people, how many sats would each person get?':
        'g) Solo existirán 21.000.000 de bitcoins. Si se repartieran a partes iguales entre 8.000.000.000 de personas, ¿cuántos sats recibiría cada una?',
    "Satoshi's Secret Codes":
        'Los códigos secretos de Satoshi',
    'Code breaking':
        'Descifrar códigos',
    'Satoshi the owl loves codes and puzzles. Crack the codes to read the secret messages!':
        'Al búho Satoshi le encantan los códigos y los acertijos. ¡Descifra los códigos y lee los mensajes secretos!',
    'Code 1: Number code':
        'Código 1: números',
    "Code 2: Satoshi's shift code":
        'Código 2: el salto de Satoshi',
    'Cypherpunks use secret codes (cryptography) to keep messages private. Bitcoin uses cryptography as a seal that proves who sent a payment (turn the page!). Here is an easy code: Satoshi moved every letter 3 steps forward in the alphabet (A became D, B became E...). To decode, find each code letter in the top row and write the letter underneath it.':
        'Los cypherpunks usan códigos secretos (criptografía) para que los mensajes sean privados. Bitcoin usa la criptografía como un sello que demuestra quién envió un pago (¡pasa la página!). Aquí tienes un código fácil: Satoshi movió cada letra 3 puestos hacia delante en el alfabeto (la A pasó a ser D, la B pasó a ser E...). Para descifrarlo, busca cada letra en la fila de arriba y escribe la letra que hay debajo.',
    'code letter (top)  ->  real letter (bottom)':
        'letra en clave (arriba)  ->  letra real (abajo)',
    'What do you think this message means? Talk about it with a grown-up!':
        '¿Qué crees que significa este mensaje? ¡Coméntalo con un adulto!',
    'Did you know? The very first bitcoin payment ever was sent by Satoshi Nakamoto to a cypherpunk called Hal Finney, in January 2009. Can you guess who Hal the panther is named after?':
        '¿Sabías que el primer pago en bitcoin de la historia lo envió Satoshi Nakamoto a un cypherpunk llamado Hal Finney, en enero de 2009? ¿Adivinas por quién se llama así la pantera Hal?',
    'Your nym':
        'Tu nym',
    'Your private key (nsec)':
        'Tu clave privada (nsec)',
    'Your home address':
        'La dirección de tu casa',
    'Your favourite hero':
        'Tu héroe favorito',
    'Your password':
        'Tu contraseña',
    'Your npub (your public Nostr key)':
        'Tu npub (tu clave pública de Nostr)',
    "Your seed phrase (a wallet's 12 or 24 secret words)":
        'Tu frase semilla (12 o 24 palabras secretas)',
    'A Lightning invoice QR code, so a friend can pay you':
        'Un QR de factura Lightning para que te paguen',
    'Your real name and your school':
        'Tu nombre real y tu escuela',
    'A photo of your face':
        'Una foto de tu cara',
    'Cypherpunk Privacy Quest':
        'La misión de privacidad cypherpunk',
    'Privacy':
        'Privacidad',
    'Cypherpunks write code to protect people\'s privacy and freedom, just like Satoshi and Hal in our story. In 1993 a cypherpunk called Eric Hughes wrote: "Privacy is the power to selectively reveal oneself to the world." That means YOU choose what to share, and who to share it with.':
        'Los cypherpunks escriben código para proteger la privacidad y la libertad de las personas, como Satoshi y Hal en nuestra historia. En 1993, el cypherpunk Eric Hughes escribió que tener privacidad es poder elegir qué muestras de ti al mundo. Eso significa que TÚ eliges qué compartes y con quién.',
    'What is a cypherpunk?':
        '¿Qué es un cypherpunk?',
    'Online: share it or keep it secret?':
        'En internet: ¿lo compartes o lo guardas en secreto?',
    'Tick one box for each. When in doubt, keep it secret and ask a grown-up!':
        'Marca una casilla en cada fila. Si dudas, ¡guárdalo en secreto y pregunta a un adulto!',
    'OK to share':
        'Compartir',
    'Keep secret!':
        '¡Secreto!',
    "Nostr is how people chat and post in the Lightning Piggy app. You don't need an email address or phone number: you get two keys instead. Your npub is like your letterbox: anyone can know it and send you notes. Your nsec is the key that opens it. Never share it with anyone! If you lose it, you cannot get your account back, so a grown-up should help you keep a backup somewhere safe.":
        'Nostr es lo que se usa para chatear y publicar en la app de Lightning Piggy. No necesitas correo electrónico ni número de teléfono: en su lugar recibes dos claves. Tu npub es como tu buzón: cualquiera puede conocerlo y dejarte notas. Tu nsec es la llave que lo abre. ¡No se la des nunca a nadie! Si la pierdes, no podrás recuperar tu cuenta, así que un adulto debería ayudarte a guardar una copia en un lugar seguro.',
    'Your keys, explained':
        'Tus claves, explicadas',
    'ESP32 board':
        'Placa ESP32',
    "The tiny computer: the piggy's brain":
        'La computadora: el cerebro del cerdito',
    'Screen':
        'Pantalla',
    'Shows how many sats you have saved':
        'Muestra cuántos sats has ahorrado',
    'USB-C cable':
        'Cable USB-C',
    'Gives the piggy power':
        'Le da energía al cerdito',
    'Connects the piggy to the internet':
        'Conecta el cerdito a internet',
    'Wallet':
        'Monedero',
    'Where the sats really live (the piggy only watches it)':
        'Donde viven los sats (el cerdito solo mira)',
    'Case':
        'Carcasa',
    'Keeps the parts safe, and makes it look like a pig!':
        '¡Protege las piezas y parece un cerdito!',
    'Lightning Address or QR code':
        'Dirección Lightning o QR',
    'Lets family and friends send you sats':
        'Permite que familia y amigos te envíen sats',
    "A friend scans your piggy's QR code":
        'Un amigo escanea el código QR de tu cerdito',
    'Sats zoom across the Lightning Network':
        'Los sats vuelan por la red Lightning',
    'The sats land in your wallet':
        'Los sats llegan a tu monedero',
    "Your piggy's screen shows the new total":
        'La pantalla de tu cerdito muestra el nuevo total',
    'How a Lightning Piggy Works':
        'Cómo funciona un Lightning Piggy',
    'Build workshop':
        'Taller',
    'A Lightning Piggy is a tiny computer that watches a wallet and shows the sats inside. At a Group Build Workshop, builders put one together in about an hour!':
        'Un Lightning Piggy es una computadora diminuta que vigila un monedero y muestra los sats que hay dentro. ¡En un taller de montaje en grupo se arma uno en más o menos una hora!',
    '1. Match each part to its job':
        '1. Une cada pieza con su función',
    'Draw a line from each part to the job it does.':
        'Traza una línea de cada pieza a lo que hace.',
    '2. Follow the sats!':
        '2. ¡Sigue a los sats!',
    'Number the boxes 1 to 4 to show how sats travel to your piggy.':
        'Numera las casillas del 1 al 4 para mostrar cómo viajan los sats hasta tu cerdito.',
    'Lightning Piggy is open source: anyone can read its code, build one and help make it better. Ask a grown-up if there is a build workshop or maker space near you!':
        'Lightning Piggy es de código abierto: cualquiera puede leer su código, construir uno y ayudar a mejorarlo. ¡Pregunta a un adulto si hay un taller o un espacio maker cerca de ti!',
    'Piggy Build Challenge':
        'Reto: construye tu Piggy',
    'Design & build':
        'Diseña y construye',
    'Design a piggy bank case for a Lightning Piggy device. You can build it from cardboard, clay or recycled things. Plan it here first!':
        'Diseña una carcasa de alcancía para un Lightning Piggy. Puedes hacerla con cartón, plastilina o cosas recicladas. ¡Planéala aquí primero!',
    'Front view':
        'De frente',
    'Side view':
        'De lado',
    'My case is called:':
        'Mi carcasa se llama:',
    'My materials':
        'Mis materiales',
    'Cardboard':
        'Cartón',
    'Clay':
        'Plastilina',
    'Recycled boxes or bottles':
        'Cajas o botellas recicladas',
    'Tape and glue':
        'Cinta y pegamento',
    'Paint':
        'Pintura',
    'Something else: ____________':
        'Otra cosa: ____________',
    'Designer checklist':
        'Lista del diseñador',
    'A window, so you can see the screen':
        'Una ventana para ver la pantalla',
    'A hole for the USB-C cable':
        'Un agujero para el cable USB-C',
    'A way to open it, to fix things':
        'Se puede abrir para arreglarlo',
    'Strong enough to carry':
        'Bastante fuerte para llevarlo',
    'A lightning bolt somewhere!':
        '¡Un rayo en algún sitio!',
    'It looks like a hero':
        'Parece un héroe',
    'Ask a grown-up to help with scissors and glue. If you share a photo of your build online, show the piggy, not your face or your home!':
        'Pide ayuda a un adulto con las tijeras y el pegamento. Si compartes una foto en internet, ¡enseña el cerdito, no tu cara ni tu casa!',
    'Piggy Pips: Randomness Lab':
        'Piggy Pips: laboratorio del azar',
    'Bitcoin keys':
        'Claves de Bitcoin',
    "A Bitcoin key starts with a secret number that nobody can guess. At the Piggy Pips workshop, smart savers make one by drawing words from a bowl. Let's try with a coin!":
        'Una clave de Bitcoin empieza con un número secreto que nadie puede adivinar. En el taller Piggy Pips, los ahorradores listos crean uno sacando palabras de un cuenco. ¡Probemos con una moneda!',
    '1. Flip a coin 24 times':
        '1. Lanza una moneda 24 veces',
    'Write H for heads or T for tails. Never pick the side you like: let the coin decide!':
        'Escribe C si sale cara o X si sale cruz. No elijas el lado que te guste: ¡que decida la moneda!',
    'Heads:':
        'Cara:',
    'Tails:':
        'Cruz:',
    'Did you get exactly 12 each? Why not?':
        '¿Salieron justo 12 caras y 12 cruces? ¿Por qué no?',
    '2. Make a practice secret':
        '2. Crea un secreto de práctica',
    'Flip 4 times for each word. Heads scores the number above the box; tails scores 0. Add up your score and find your word in the list.':
        'Lanza 4 veces para cada palabra. Cara vale el número que hay sobre la casilla; cruz vale 0. Suma tus puntos y busca tu palabra en la lista.',
    'PRACTICE ONLY! This is a game. Never use words from this book, or words made while other people are watching, for a real wallet. A real Bitcoin seed is made alone, with a trusted grown-up, and is never typed into a phone, a computer or a website.':
        '¡SOLO PARA PRACTICAR! Esto es un juego. Nunca uses palabras de este libro, ni palabras creadas delante de otras personas, para un monedero de verdad. Una frase semilla real se crea a solas, con un adulto de confianza, y nunca se escribe en un teléfono, una computadora ni una web.',
    '3. Mind-blowing maths':
        '3. Matemáticas alucinantes',
    'a) With 16 words, how many different 2-word secrets can you make? (16 x 16)':
        'a) Con 16 palabras, ¿cuántos secretos de 2 palabras puedes crear? (16 x 16)',
    'b) How many different 3-word secrets?':
        'b) ¿Cuántos secretos distintos de 3 palabras?',
    'c) Each real Bitcoin word is like 11 coin flips. How many flips for 11 words?':
        'c) Cada palabra real de Bitcoin vale 11 lanzamientos. ¿Cuántos son 11 palabras?',
    "Bitcoin's Magic Numbers":
        'Los números mágicos de Bitcoin',
    'Bitcoin runs on a few clever numbers that never change. Nobody is in charge of them: not a king, not a bank, not a president. Work them out!':
        'Bitcoin funciona con unos números muy listos que nunca cambian. Nadie los controla: ni un rey, ni un banco, ni un presidente. ¡Calcúlalos!',
    "1. Bitcoin's heartbeat":
        '1. El latido de Bitcoin',
    'All over the world, a new block of Bitcoin payments is added about every 10 minutes, day and night.':
        'En todo el mundo se añade un nuevo bloque de pagos de Bitcoin cada 10 minutos más o menos, de día y de noche.',
    'a) How many blocks in one hour?':
        'a) ¿Cuántos bloques en una hora?',
    'b) How many blocks in one day? (24 hours)':
        'b) ¿Cuántos bloques en un día? (24 horas)',
    'c) How many blocks in two weeks? (14 days)':
        'c) ¿Cuántos bloques en dos semanas? (14 días)',
    "Your answer to c) is special: every two weeks, Bitcoin checks itself and makes its puzzle harder or easier, to keep the heartbeat steady. A thermostat with nobody's hand on the dial!":
        'Tu respuesta a la c) es especial: cada dos semanas, Bitcoin se revisa y hace su acertijo más difícil o más fácil para que el latido siga a buen ritmo. ¡Un termostato que nadie toca!',
    '2. The halving staircase':
        '2. La escalera del halving',
    'Miners who add a block earn new bitcoin. Every 210,000 blocks (about 4 years) that reward is cut in half. Fill in the steps!':
        'Los mineros que añaden un bloque ganan bitcoins nuevos. Cada 210.000 bloques (unos 4 años), ese premio se reduce a la mitad. ¡Completa los escalones!',
    '3. Where does 21 million come from?':
        '3. ¿De dónde salen los 21 millones?',
    'Add up the staircase forever (50 + 25 + 12.5 + ...) and you get closer and closer to 100, but never past it. Each era has 210,000 blocks.':
        'Suma la escalera para siempre (50 + 25 + 12,5 + ...) y te acercas cada vez más a 100, pero nunca lo pasas. Cada era tiene 210.000 bloques.',
    'bitcoin, and not one more!':
        'bitcoins, ¡ni uno más!',
    '4. The shrinking treasure':
        '4. El tesoro menguante',
    'In era 1, miners dug up 10,500,000 bitcoin. Each era digs up half as much as the one before.':
        'En la era 1, los mineros sacaron 10.500.000 bitcoins. Cada era saca la mitad que la anterior.',
    'a) Era 2:':
        'a) Era 2:',
    'b) Era 3:':
        'b) Era 3:',
    'Did you know? A well-shuffled pack of cards is almost certainly in an order that has never existed before! Huge random numbers keep Bitcoin keys safe.':
        '¿Sabías que una baraja bien mezclada casi seguro está en un orden que nunca ha existido? ¡Los números aleatorios enormes protegen las claves de Bitcoin!',
    'Piglet Treasure Map':
        'El mapa del tesoro de los Piglets',
    'Map reading':
        'Leer mapas',
    'In real life, Piglets are hidden treasure tags you can hunt for with the Lightning Piggy app. Some even hold real sats! Use the letters across the top and the numbers down the side to find each square. (C2 means column C, row 2.)':
        'En la vida real, los Piglets son etiquetas de tesoro escondidas que puedes buscar con la app de Lightning Piggy. ¡Algunas tienen sats de verdad! Usa las letras de arriba y los números de la izquierda para encontrar cada casilla. (C2 es la columna C, fila 2.)',
    '1. Draw a little piglet in each of these squares: C2, F4, A5 and E7.':
        '1. Dibuja un cerdito en cada una de estas casillas: C2, F4, A5 y E7.',
    '2. Which square is the rabbit hole in?':
        '2. ¿En qué casilla está la madriguera?',
    '3. Who is waiting for you in square G2?':
        '3. ¿Quién te espera en la casilla G2?',
    '4. Start at the rabbit hole. Go 2 squares up and 1 square left. Who do you meet?':
        '4. Empieza en la madriguera. Sube 2 casillas y ve 1 a la izquierda. ¿A quién encuentras?',
    '5. How many trees can you count on the map?':
        '5. ¿Cuántos árboles hay en el mapa?',
    '6. Which square is the treasure chest in?':
        '6. ¿En qué casilla está el cofre del tesoro?',
    'Treasure hunting in real life? Always go with a grown-up, stay safe near roads and water, and never post where you live.':
        '¿Buscas tesoros de verdad? Ve siempre con un adulto, ten cuidado cerca de calles y agua, y nunca publiques dónde vives.',
    'Lightning Crossword':
        'Crucigrama Lightning',
    'Crossword':
        'Crucigrama',
    'Use the clues to fill in the grid. Most of the answers are in the origin story!':
        'Usa las pistas para rellenar el crucigrama. ¡Casi todas las respuestas están en la historia!',
    'Across':
        'Horizontales',
    'Down':
        'Verticales',
    'How many sats are in 1 bitcoin?':
        '¿Cuántos sats hay en 1 bitcoin?',
    'How many bitcoin will there ever be?':
        '¿Cuántos bitcoins habrá en total?',
    '21 million':
        '21 millones',
    'As many as people want':
        'Los que la gente quiera',
    '1 billion':
        '1.000 millones',
    'Who created Bitcoin?':
        '¿Quién creó Bitcoin?',
    'Someone using the nym Satoshi Nakamoto':
        'Alguien con el nym Satoshi Nakamoto',
    'A big bank':
        'Un gran banco',
    'Schifty the monkey':
        'El mono Schifty',
    'Where are the bitcoin of a Lightning Piggy really kept?':
        '¿Dónde se guardan de verdad los bitcoins de un Lightning Piggy?',
    "Inside the piggy's tummy":
        'En la barriga del cerdito',
    'In the wallet it is connected to':
        'En el monedero al que está conectado',
    'Under the bed':
        'Debajo de la cama',
    '"Not your keys, not your coins" means...':
        '«Si no son tus claves, no son tus monedas» significa...',
    'If someone else holds your keys, they really control your coins':
        'Si otro tiene tus claves, en realidad controla tus monedas',
    'Keys are made of coins':
        'Las claves están hechas de monedas',
    'Never lose your house keys':
        'No pierdas nunca las llaves de casa',
    'What is a nym?':
        '¿Qué es un nym?',
    "A made-up name you use online, so you don't have to share your real name":
        'Un nombre inventado para internet, así no tienes que dar tu nombre real',
    'A kind of sandwich':
        'Un tipo de sándwich',
    'Who should you share your private key (nsec) or seed phrase with?':
        '¿Con quién debes compartir tu clave privada (nsec) o tu frase semilla?',
    'Nobody, not even your best friend':
        'Con nadie, ni con tu mejor amigo',
    'Your best friend':
        'Con tu mejor amigo',
    'Anyone who asks nicely':
        'Con quien lo pida con amabilidad',
    'On Nostr, who is in charge of your account?':
        'En Nostr, ¿quién controla tu cuenta?',
    'You are, because you hold the keys':
        'Tú, porque tienes las claves',
    'The company that made the app':
        'La empresa que hizo la app',
    'Whoever has the most followers':
        'Quien tenga más seguidores',
    'Lightning Piggy is "open source". That means...':
        'Lightning Piggy es «de código abierto». Eso significa...',
    'Anyone can see, learn from and improve its code':
        'Cualquiera puede ver, aprender y mejorar su código',
    'Its lid is always open':
        'Su tapa siempre está abierta',
    "It's only open on Sundays":
        'Solo abre los domingos',
    'Smart Saver Quiz':
        'Test del ahorrador listo',
    'Quiz':
        'Test',
    'Tick the right answer. Some of these were in the book... and some you might need to ask a grown-up about!':
        'Marca la respuesta correcta. Algunas están en el libro... ¡y para otras quizá tengas que preguntar a un adulto!',
    'Invent Your Own Lightning Hero':
        'Inventa tu propio héroe Lightning',
    'Character Design Challenge':
        'Reto de diseño de personajes',
    'Lightning Piggy escaped down a rabbit hole and found freedom. Invent a new hero for his story! Give it a lightning bolt, big friendly eyes and a sign that shows its sats.':
        'Lightning Piggy escapó por una madriguera y encontró la libertad. ¡Inventa un nuevo héroe para su historia! Ponle un rayo, unos ojos grandes y simpáticos y un cartel con sus sats.',
    'Draw your hero holding this sign!':
        '¡Dibuja a tu héroe con este cartel!',
    "My hero's nym:":
        'El nym de mi héroe:',
    'What animal is it?':
        '¿Qué animal es?',
    'Its superpower:':
        'Su superpoder:',
    'What is it saving sats for?':
        '¿Para qué ahorra sats?',
    'Design a Wallet Card':
        'Diseña una tarjeta de monedero',
    'Design':
        'Diseño',
    "In the Lightning Piggy phone app, every wallet gets its own card design, like the Bee, the Whale and the Wise Owl. Now it's your turn to be the designer!":
        'En la app de Lightning Piggy, cada monedero tiene su propia tarjeta, como la Abeja, la Ballena y el Búho Sabio. ¡Ahora te toca a ti ser el diseñador!',
    'My Wallet':
        'Mi monedero',
    '21,000 sats':
        '21.000 sats',
    'Designer rules: put your character on the RIGHT, so the balance on the left is easy to read. Use bold black outlines, big eyes and lots of colourful paint splatters!':
        'Reglas de diseño: pon tu personaje a la DERECHA, para que el saldo de la izquierda se lea bien. ¡Usa contornos negros gruesos, ojos grandes y muchas manchas de pintura de colores!',
    'Card name: ____________':
        'Nombre de la tarjeta: ____________',
    'My Sats Savings Tracker':
        'Mi registro de ahorro en sats',
    'Saving':
        'Ahorro',
    'Saving is a superpower! Pick a goal, then colour in one coin each time you save.':
        '¡Ahorrar es un superpoder! Elige una meta y colorea una moneda cada vez que ahorres.',
    "I'm saving for:":
        'Ahorro para:',
    'Each coin =':
        '1 moneda =',
    'My goal:':
        'Mi meta:',
    'Every coin brings you closer to your goal!':
        '¡Cada moneda te acerca a tu meta!',
    'My chore chart':
        'Mi tabla de tareas',
    'Mon':
        'Lun',
    'Tue':
        'Mar',
    'Wed':
        'Mié',
    'Thu':
        'Jue',
    'Fri':
        'Vie',
    'Sat':
        'Sáb',
    'Sun':
        'Dom',
    'Chore (and sats)':
        'Tarea (y sats)',
    'Smart Saver':
        'Diploma de',
    'Certificate':
        'Ahorrador Listo',
    'This certificate is proudly awarded to the Lightning Hero known as':
        'Este diploma se entrega con orgullo al héroe Lightning conocido como',
    '(write your nym here, not your real name)':
        '(escribe aquí tu nym, no tu nombre real)',
    'for finishing the Lightning Piggy Colour, Puzzle & Learn Book. You are now an official Lightning Hero: a smart saver who knows that every sat counts!':
        'por terminar el libro de Lightning Piggy Colorea, resuelve y aprende. Ya eres un héroe Lightning oficial: ¡un ahorrador listo que sabe que cada sat cuenta!',
    'Date (or block height!)':
        'Fecha (¡o altura de bloque!)',
    'Signed with your nym':
        'Firmado con tu nym',
    '1) Piggy 3, Penguin 6, Lion 8.  2) 5 + 3 = 8 sats; 9 - 4 = 5 sats; 2 x 5 = 10 sats; 10 / 2 = 5 sats each.':
        '1) Piggy 3, Penguin 6, Lion 8.  2) 5 + 3 = 8 sats; 9 - 4 = 5 sats; 2 x 5 = 10 sats; 10 / 2 = 5 sats cada uno.',
    'a) 50 + 20 = 70 sats  b) 3 x 100 = 300 sats  c) 400 - 150 = 250 sats  d) 7 x 30 = 210 sats  e) Neither! Both earn 100 sats (2 x 50 = 5 x 20).  f) 240 / 2 = 120 sats':
        'a) 50 + 20 = 70 sats  b) 3 x 100 = 300 sats  c) 400 - 150 = 250 sats  d) 7 x 30 = 210 sats  e) ¡Ninguna! Las dos dan 100 sats (2 x 50 = 5 x 20).  f) 240 / 2 = 120 sats',
    'a) 50,000,000 sats  b) 100,000 sats  c) 210,000 sats = 0.0021 BTC  d) 14 weeks  e) 500 sats  f) 21 sats  g) 21,000,000 x 100,000,000 / 8,000,000,000 = 262,500 sats each':
        'a) 50.000.000 sats  b) 100.000 sats  c) 210.000 sats = 0,0021 BTC  d) 14 semanas  e) 500 sats  f) 21 sats  g) 21.000.000 x 100.000.000 / 8.000.000.000 = 262.500 sats cada una',
    '1) See the map.  2) E5  3) Satoshi  4) Hodlnaut (E5 -> E3 -> D3)  ':
        '1) Mira el mapa.  2) E5  3) Satoshi  4) Hodlnaut (E5 -> E3 -> D3)  ',
    'Top-left to bottom-right: ':
        'De arriba izquierda a abajo derecha: ',
    'Piggy -> 3rd shadow, Hodlnaut -> 5th, Torogoz -> 4th, Satoshi -> 2nd, White Rabbit -> 1st.':
        'Piggy -> 3.ª sombra, Hodlnaut -> 5.ª, Torogoz -> 4.ª, Satoshi -> 2.ª, Conejo Blanco -> 1.ª',
    'The sun is orange; a cloud is missing; the small tree by the rabbit is gone; a coin is missing; there is an extra lightning bolt; the big tree is pink; the pink flower is gone.':
        'El sol es naranja; falta una nube; no está el arbolito junto al conejo; falta una moneda; hay un rayo de más; el árbol grande es rosa; no está la flor rosa.',
    'OK to share: ':
        'Se puede compartir: ',
    '.  Keep secret: ':
        '.  Secreto: ',
    ' (left to right).':
        ' (de izquierda a derecha).',
    'Craig the rat: he sent the piggy the wrong way, towards the killer ants.':
        'La rata Craig: mandó al cerdito por el camino equivocado, hacia las hormigas asesinas.',
    'Answers (part 1)':
        'Respuestas (parte 1)',
    "No peeking... unless you're done!":
        'No mires... ¡a menos que hayas terminado!',
    'Maze: ':
        'Laberinto: ',
    'the rabbit hole':
        'la madriguera',
    'the deep tunnels':
        'los túneles profundos',
    'Word search: ':
        'Sopa de letras: ',
    "Who's the trickster?":
        '¿Quién es el tramposo?',
    'Answers (part 2)':
        'Respuestas (parte 2)',
    'Great work, Lightning hero!':
        '¡Buen trabajo, héroe Lightning!',
    'Answers (part 3)':
        'Respuestas (parte 3)',
    'You did it!':
        '¡Lo lograste!',
    'Lightning Piggy: Colour, Puzzle & Learn Book':
        'Lightning Piggy: Colorea, resuelve y aprende',
    'Made with the Lightning Piggy heroes':
        'Hecho con los héroes de Lightning Piggy',
    'A colouring and activity book for smart savers aged 6-14':
        'Un libro para colorear y de actividades para ahorradores listos de 6 a 14 años',
    'Colour Lightning Piggy!':
        '¡Colorea a Lightning Piggy!',
    'Lightning Piggy is a Bitcoin piggy bank. His screen shows how many sats you have saved!':
        'Lightning Piggy es una alcancía de Bitcoin. ¡Su pantalla muestra cuántos sats has ahorrado!',
    'Colour Hodlnaut!':
        '¡Colorea a Hodlnaut!',
    'Hodlnaut the space cat floats deep in the rabbit hole and gave Piggy a lightning-bolt headlight to find the way.':
        'El gato espacial Hodlnaut flota en lo más hondo de la madriguera y le dio a Piggy una linterna con forma de rayo para encontrar el camino.',
    'Down the Rabbit Hole':
        'Por la madriguera',
    'Help Lightning Piggy find his way through the rabbit hole to the Chamber of Answers.':
        'Ayuda a Lightning Piggy a cruzar la madriguera hasta la Cámara de las Respuestas.',
    'Colour Schifty!':
        '¡Colorea a Schifty!',
    'Schifty the golden monkey wanted to swap Piggy\'s light for a lump of rock. Piggy politely said: "No, thank you!"':
        'El mono dorado Schifty quería cambiarle la luz a Piggy por una piedra. Piggy dijo con educación: «¡No, gracias!»',
    'Colour the White Rabbit!':
        '¡Colorea al Conejo Blanco!',
    'The orange-eyed white rabbit knows every tunnel of the rabbit hole. She gave Piggy a map!':
        'El Conejo Blanco, de ojos naranjas, conoce todos los túneles de la madriguera. ¡Le dio un mapa a Piggy!',
    'Word Search: Easy':
        'Sopa de letras: fácil',
    'Find the 10 words. They go across (left to right) or down (top to bottom). Tick each word when you find it!':
        'Encuentra las 10 palabras. Van en horizontal (de izquierda a derecha) o en vertical (de arriba abajo). ¡Marca cada palabra cuando la encuentres!',
    'Colour Satoshi!':
        '¡Colorea a Satoshi!',
    "Satoshi the wise owl writes code in the Chamber of Answers. Bitcoin's creator used the nym Satoshi Nakamoto, and to this day nobody knows who they really are!":
        'El sabio búho Satoshi escribe código en la Cámara de las Respuestas. El creador de Bitcoin usaba el nym Satoshi Nakamoto, ¡y hasta hoy nadie sabe quién es en realidad!',
    'Colour Hal!':
        '¡Colorea a Hal!',
    'Hal the panther is a cypherpunk: someone who writes code to keep people private and free.':
        'La pantera Hal es cypherpunk: alguien que escribe código para que la gente tenga privacidad y libertad.',
    'The Deep, Deep Tunnels':
        'Los túneles profundos',
    'The rabbit hole goes very deep indeed! Can you find the only path to the Chamber of Answers?':
        '¡La madriguera es profundísima! ¿Encuentras el único camino a la Cámara de las Respuestas?',
    'Colour Torogoz!':
        '¡Colorea a Torogoz!',
    "Torogoz is a real bird too! It's the national bird of El Salvador, and it led Piggy out to a new, free world.":
        '¡El torogoz también es un pájaro de verdad! Es el ave nacional de El Salvador, y guio a Piggy hacia un mundo nuevo y libre.',
    'Colour Lightning Penguin!':
        '¡Colorea a Lightning Penguin!',
    'Lightning Penguin was one of the very first heroes you could choose to show on a Lightning Piggy screen.':
        'Lightning Penguin fue uno de los primeros héroes que se podían elegir para la pantalla de un Lightning Piggy.',
    'Colour Lightning Dino!':
        '¡Colorea a Lightning Dino!',
    'Secret tip: tap the little lightning bolt on a Lightning Piggy screen 3 times fast, and a hidden jumping game appears!':
        'Truco secreto: toca 3 veces rápido el rayito de la pantalla de un Lightning Piggy, ¡y aparece un juego de saltos escondido!',
    'Colour Lightning Lion!':
        '¡Colorea a Lightning Lion!',
    'Lightning Lion is brave! It takes courage to save your sats instead of spending them straight away.':
        '¡Lightning Lion es valiente! Hace falta valor para ahorrar tus sats en vez de gastarlos enseguida.',
    'Colour Lightning Llama!':
        '¡Colorea a Lightning Llama!',
    'Lightning Llama is calm and patient. Saving a little bit every week really adds up!':
        'Lightning Llama es tranquila y paciente. ¡Ahorrar un poquito cada semana suma mucho!',
    'Word Search: Brain-Buster':
        'Sopa de letras: reto de genios',
    'Find the 15 words. They can go across, down, diagonally... and even backwards!':
        'Encuentra las 15 palabras. Pueden ir en horizontal, en vertical, en diagonal... ¡y hasta al revés!',
    'Colour Lightning Honey Badger!':
        '¡Colorea a Lightning Honey Badger!',
    'Honey badgers are famous for never giving up. Bitcoiners love them!':
        'Los tejones de la miel son famosos por no rendirse nunca. ¡A los bitcoiners les encantan!',
    'Colour the Lightning Family!':
        '¡Colorea a la familia Lightning!',
    'Cluck! The chicken is a hero of the Lightning Family.':
        '¡Cloc, cloc! La gallina es una heroína de la familia Lightning.',
    'A loyal friend who always guards the piggy bank.':
        'Un amigo fiel que siempre vigila la alcancía.',
    "Squirrels save nuts for winter. That's saving!":
        'Las ardillas guardan nueces para el invierno. ¡Eso es ahorrar!',
    'McPiggy is Lightning Piggy in his work cap.':
        'McPiggy es Lightning Piggy con su gorra de trabajo.',
    'Colour the Friends!':
        '¡Colorea a los amigos!',
    'Kiki is a friend from Ubel Owl Studios.':
        'Kiki es una amiga de Ubel Owl Studios.',
    "Rufus is Kiki's pal from Ubel Owl Studios.":
        'Rufus es el compañero de Kiki en Ubel Owl Studios.',
    'Toby is ready for an adventure!':
        '¡Toby está listo para una aventura!',
    'Ubel Owl gives the studio its name.':
        'Ubel Owl le da nombre al estudio.',
    'Colour Lightning Piggy Love!':
        '¡Colorea a Lightning Piggy Love!',
    'Thank you for colouring, puzzling and learning with the Lightning heroes. We love you!':
        'Gracias por colorear, resolver y aprender con los héroes Lightning. ¡Te queremos!',
    'Lightning Piggy - Colour, Puzzle & Learn Book.pdf':
        'Lightning Piggy - Colorea, resuelve y aprende (español).pdf',
    'START':
        'SALIDA',
    'bitcoin':
        'bitcoins',
    'level':
        'nivel',
    'blocks':
        'bloques',
    '21,000':
        '21.000',
    'FINISH':
        'META',
    '1,000,000':
        '1.000.000',
    '100,000,000':
        '100.000.000',
    '100  x  210,000  =':
        '100  x  210.000  =',
    'Dot-to-dot':
        'Une los puntos',
}


def num(n):
    """Spanish number format: 21000 -> '21.000'."""
    return f"{n:,}".replace(",", ".")


SRC = [
    ('labels = ["bolts", "coins", "keys", "piggies", "stars"]',
     'labels = ["rayos", "monedas", "llaves", "cerditos", "estrellas"]'),
    ('("easy" if name == "easy" else "tricky")', '("fácil" if name == "easy" else "reto de genios")'),
    # helpers available to the generated book
    ("def shift(s, k):", "from lang_es import num\n\n\ndef shift(s, k):"),
    # puzzle words
    ('SUD_LETTERS = {"piggy": "P", "hodlnaut": "H", "rabbit": "R",',
     'SUD_LETTERS = {"piggy": "P", "hodlnaut": "H", "rabbit": "C",'),
    ('MSG1 = "SAVE YOUR SATS"', 'MSG1 = "AHORRA TUS SATS"'),
    ('MSG2 = "NOT YOUR KEYS, NOT YOUR COINS"', 'MSG2 = "TUS CLAVES, TUS MONEDAS"'),
    ('''PIP_WORDS = ["PIGGY", "BOLT", "COIN", "OWL", "MOON", "ZAP", "ACORN", "STORM",
             "HOLE", "MAP", "CAT", "RABBIT", "TREE", "KEY", "STAR", "NUT"]''',
     '''PIP_WORDS = ["CERDO", "RAYO", "ORO", "BÚHO", "LUNA", "ZAP", "FLOR", "NUBE",
             "HOYO", "MAPA", "GATO", "PATO", "ÁRBOL", "CLAVE", "SOL", "NUEZ"]'''),
    ('["PIGGY", "SATS", "SAVE", "OWL", "RABBIT", "BOLT", "ZAP", "COIN", "NYM", "MAP"]',
     '["CERDO", "SATS", "AHORRA", "BUHO", "CONEJO", "RAYO", "ZAP", "MONEDA", "NYM", "MAPA"]'),
    ('''["LIGHTNING", "BITCOIN", "HODLNAUT", "SATOSHI", "TOROGOZ", "SCHIFTY", "PANTHER",
                                "WALLET", "NOSTR", "PIGLET", "SAVINGS", "KEYS", "PRIVACY", "FREEDOM", "TREASURE"]''',
     '''["RELAMPAGO", "BITCOIN", "HODLNAUT", "SATOSHI", "TOROGOZ", "SCHIFTY", "PANTERA",
                                "MONEDERO", "NOSTR", "PIGLET", "AHORROS", "CLAVES", "PRIVACIDAD", "LIBERTAD", "TESORO"]'''),
    # crossword: Spanish words and clues
    ('''CW_CLUES = {
    "PIGGY": "Our pink hero who saves sats",
    "SATOSHI": "The wise owl in the Chamber of Answers",
    "HAL": "The panther who writes code with Satoshi",
    "TOROGOZ": "Colourful songbird that leads Piggy to a new world",
    "HODLNAUT": "Space cat who gives Piggy a lightning-bolt headlight",
    "RABBIT": "Orange-eyed and white, it knows the hole very well",
    "MAP": "What the rabbit gives Piggy to find the way",
    "SATS": "Tiny pieces of a bitcoin",
    "LIGHTNING": "It struck the truck during the big storm",
    "WALLET": "Where your bitcoin are kept safe",
    "SCHIFTY": "Golden monkey who wanted to swap for a lump of rock",
    "ANTS": "Craig sent Piggy towards a nest of killer ...",
    "CODE": "Satoshi and Hal are busy writing this",
    "NYM": "A made-up name you use online instead of your real name",
}''', '''CW_CLUES = {
    "PIGGY": "Nuestro héroe rosa que ahorra",
    "SATOSHI": "El búho sabio de la Cámara",
    "HAL": "La pantera que programa",
    "TOROGOZ": "Pájaro que saca a Piggy del hoyo",
    "HODLNAUT": "Gato espacial con linterna",
    "CONEJO": "Blanco y de ojos naranjas",
    "MAPA": "Se lo da el conejo a Piggy",
    "SATS": "Trocitos de un bitcoin",
    "RAYO": "Cayó sobre el camión",
    "MONEDERO": "Aquí guardas tus bitcoins",
    "SCHIFTY": "Mono dorado que quiso un trueque",
    "HORMIGAS": "Craig mandó a Piggy hacia las...",
    "CODIGO": "Lo escriben Satoshi y Hal",
    "NYM": "Nombre inventado para internet",
}'''),
    # f-strings
    ('f"Word {r + 1}:"', 'f"Palabra {r + 1}:"'),
    ('f"Join all {page_dots.n} dots to reveal Lightning Piggy!"',
     'f"¡Une los {page_dots.n} puntos y descubre a Lightning Piggy!"'),
    ('''a["count"] = ", ".join(f"{v} {k if k != 'piggy' else 'piggie'}s" for k, v in COUNTS.items())''',
     '''a["count"] = ", ".join(f"{v} {ES_COUNT[k]}" for k, v in COUNTS.items())'''),
    ('''    a["codes"] = f"Code 1: {MSG1}.  Code 2: {MSG2}. It means: if someone else holds the keys to your " \\
                 f"bitcoin, they control it. Holding your own keys keeps your coins truly yours."''',
     '''    a["codes"] = (f"Código 1: {MSG1}.  Código 2: {MSG2}. Significa: si guardas tú tus claves, tus "
                  f"monedas son de verdad tuyas. Si otro guarda tus claves, él controla tus bitcoins.")'''),
    ('f"5) {len(MAP_TREES)} trees  6) H8")', 'f"5) {len(MAP_TREES)} árboles  6) H8")'),
    ('''    a["pips"] = (f"1) Any answer is right! Random flips are rarely exactly half and half.  "
                 f"3) a) {16 * 16} b) {16 ** 3:,} c) {11 * 11} flips")''',
     '''    a["pips"] = (f"1) ¡Todas las respuestas valen! Al azar casi nunca sale justo la mitad.  "
                 f"3) a) {16 * 16} b) {num(16 ** 3)} c) {11 * 11} lanzamientos")'''),
    ('''    a["magic"] = (f"1) a) {60 // 10} b) {6 * 24} c) {6 * 24 * 14:,} blocks  2) 50, 25, 12.5, 6.25, 3.125  "
                  f"3) {100 * 210_000:,}  4) a) {10_500_000 // 2:,} b) {10_500_000 // 4:,} bitcoin")''',
     '''    a["magic"] = (f"1) a) {60 // 10} b) {6 * 24} c) {num(6 * 24 * 14)} bloques  2) 50; 25; 12,5; 6,25; 3,125  "
                  f"3) {num(100 * 210_000)}  4) a) {num(10_500_000 // 2)} b) {num(10_500_000 // 4)} bitcoins")'''),
    ('    a = {}\n', '    a = {}\n    ES_COUNT = {"bolt": "rayos", "coin": "monedas", "key": "llaves", "piggy": "cerditos", '
                   '"star": "estrellas"}\n'),
]


# ---------- the newer pages (trading chain, now or later, good money, seal, scam, block race, build a block, guide)
TR.update({'For Grown-ups & Teachers': 'Para adultos y docentes',
 'A note before you start': 'Antes de empezar',
 "Lightning Piggy's Colour, Puzzle & Learn Book mixes colouring, puzzles and gentle learning about money and Bitcoin for smart savers aged 6-14. The heroes explain saving, trading, secret codes and how Bitcoin works through stories and games. Every page stands on its own: smart savers can start anywhere, alone or with a grown-up. The book explains how things work: it does not tell anyone what to think about money.": 'Este libro combina colorear y pasatiempos con un aprendizaje tranquilo sobre el dinero y Bitcoin, para ahorradores listos de 6 a 14 años. Los héroes explican el ahorro, el trueque, los códigos secretos y Bitcoin con historias y juegos. Cada página funciona sola: se puede empezar por cualquier página, a solas o con un adulto. El libro explica cómo funcionan las cosas, sin decir a nadie qué pensar sobre el dinero.',
 'No money, no accounts, no devices needed.': 'Sin dinero, sin cuentas, sin pantallas.',
 'Pencils, crayons and some dice are all you need. Nothing asks for a name or personal details: the heroes use a nym.': 'Solo hacen falta lápices, ceras y unos dados. Ninguna página pide un nombre ni datos personales: los héroes usan un nym.',
 'What each part teaches': 'Qué enseña cada parte',
 'Pages': 'Páginas',
 'What smart savers learn': 'Qué aprenden',
 'Age · time': 'Edad · tiempo',
 'The story and colouring pages': 'La historia y los dibujos para colorear',
 'Meet the heroes, read together, relax and colour. A calm start for every age.': 'Conocer a los héroes, leer juntos y '
                                                                                  'colorear con calma. Un comienzo '
                                                                                  'tranquilo para cualquier edad.',
 'Dot-to-dot, matching, counting, mazes, word searches, sudoku, crossword, spot the difference, treasure map': 'Punto '
                                                                                                               'a '
                                                                                                               'punto, '
                                                                                                               'unir, '
                                                                                                               'contar, '
                                                                                                               'laberintos, '
                                                                                                               'sopas '
                                                                                                               'de '
                                                                                                               'letras, '
                                                                                                               'sudoku, '
                                                                                                               'crucigrama, '
                                                                                                               'diferencias, '
                                                                                                               'mapa '
                                                                                                               'del '
                                                                                                               'tesoro',
 'Focus, counting, patience, logic, spelling and map reading.': 'Concentración, contar, paciencia, lógica, ortografía '
                                                                'y lectura de mapas.',
 'Counting and adding with sats, earning sats by helping at home, and big numbers: 1 bitcoin = 100,000,000 sats.': 'Contar '
                                                                                                                   'y '
                                                                                                                   'sumar '
                                                                                                                   'con '
                                                                                                                   'sats, '
                                                                                                                   'ganar '
                                                                                                                   'sats '
                                                                                                                   'ayudando '
                                                                                                                   'en '
                                                                                                                   'casa '
                                                                                                                   'y '
                                                                                                                   'números '
                                                                                                                   'grandes: '
                                                                                                                   '1 '
                                                                                                                   'bitcoin '
                                                                                                                   '= '
                                                                                                                   '100.000.000 '
                                                                                                                   'sats.',
 'Swap Shop: The Trading Chain': 'La tienda del trueque: la cadena de cambios',
 'Swapping things is tricky when nobody wants what you have. Money makes trading easy.': 'Intercambiar cosas es '
                                                                                         'difícil cuando nadie quiere '
                                                                                         'lo que tienes. El dinero '
                                                                                         'hace fácil el comercio.',
 'Now or Later?': '¿Ahora o después?',
 'Patience and saving goals: sometimes waiting gets you something bigger.': 'Paciencia y metas de ahorro: a veces, si '
                                                                            'esperas, consigues algo más grande.',
 'What Makes Good Money?': '¿Qué hace que el dinero sea bueno?',
 'Only 21 Million': 'Solo 21 millones',
 'What makes something work well as money, and scarcity: there will only ever be 21 million bitcoin.': 'Qué hace que '
                                                                                                       'algo funcione '
                                                                                                       'bien como '
                                                                                                       'dinero, y la '
                                                                                                       'escasez: solo '
                                                                                                       'habrá 21 '
                                                                                                       'millones de '
                                                                                                       'bitcoin.',
 "Piggy's Secret Seal": 'El sello secreto de Piggy',
 'Codes hide messages, and good keys come from real randomness. A digital signature, made with a private key that is never shared, proves who sent a message.': 'Los '
                                                                                                                                                                'códigos '
                                                                                                                                                                'esconden '
                                                                                                                                                                'mensajes '
                                                                                                                                                                'y '
                                                                                                                                                                'las '
                                                                                                                                                                'buenas '
                                                                                                                                                                'claves '
                                                                                                                                                                'nacen '
                                                                                                                                                                'del '
                                                                                                                                                                'azar. '
                                                                                                                                                                'Una '
                                                                                                                                                                'firma '
                                                                                                                                                                'hecha '
                                                                                                                                                                'con '
                                                                                                                                                                'una '
                                                                                                                                                                'clave '
                                                                                                                                                                'privada '
                                                                                                                                                                'que '
                                                                                                                                                                'nunca '
                                                                                                                                                                'se '
                                                                                                                                                                'comparte '
                                                                                                                                                                'demuestra '
                                                                                                                                                                'quién '
                                                                                                                                                                'envió '
                                                                                                                                                                'el '
                                                                                                                                                                'mensaje.',
 'Spot the Scam!': '¡Descubre la estafa!',
 'Online safety: use a nym, keep personal details private, never share seed words or keys.': 'Seguridad en internet: '
                                                                                             'usar un nym, no dar '
                                                                                             'datos personales y nunca '
                                                                                             'compartir palabras '
                                                                                             'semilla ni claves.',
 'Who Finds the Block?': '¿Quién encuentra el bloque?',
 'Build a Block': 'Construye un bloque',
 'How the network agrees and stays safe: a new block about every 10 minutes, miners, fees and the halving.': 'Cómo la '
                                                                                                             'red se '
                                                                                                             'pone de '
                                                                                                             'acuerdo '
                                                                                                             'y sigue '
                                                                                                             'segura: '
                                                                                                             'un '
                                                                                                             'bloque '
                                                                                                             'nuevo '
                                                                                                             'cada '
                                                                                                             'unos 10 '
                                                                                                             'minutos, '
                                                                                                             'mineros, '
                                                                                                             'comisiones '
                                                                                                             'y el '
                                                                                                             'halving.',
 'Smart Saver certificate': 'Diploma de Ahorrador Listo',
 'Creativity, a quiz to look back on what they learnt, a real saving goal to track at home, and a certificate to celebrate.': 'Creatividad, '
                                                                                                                              'un '
                                                                                                                              'test '
                                                                                                                              'para '
                                                                                                                              'repasar '
                                                                                                                              'lo '
                                                                                                                              'aprendido, '
                                                                                                                              'una '
                                                                                                                              'meta '
                                                                                                                              'de '
                                                                                                                              'ahorro '
                                                                                                                              'real '
                                                                                                                              'para '
                                                                                                                              'seguir '
                                                                                                                              'en '
                                                                                                                              'casa '
                                                                                                                              'y '
                                                                                                                              'un '
                                                                                                                              'diploma '
                                                                                                                              'para '
                                                                                                                              'celebrarlo.',
 'Print single pages: every activity works on its own.': 'Imprimir páginas sueltas: cada actividad funciona sola.',
 'The dice race (Who Finds the Block?) works best in groups of 3-4. Every miner needs two dice.': 'La carrera de dados '
                                                                                                  '(¿Quién encuentra '
                                                                                                  'el bloque?) va '
                                                                                                  'mejor en grupos de '
                                                                                                  '3-4. Cada minero '
                                                                                                  'necesita dos dados.',
 'The TALK ABOUT IT AT HOME boxes make good homework conversation starters.': 'Los recuadros HABLA DE ESTO EN CASA son '
                                                                              'buenos temas de conversación como '
                                                                              'deberes.',
 'The answers are at the back of the book.': 'Las respuestas están al final del libro.',
 'Using it in class': 'En el aula',
 'A note on safety': 'Sobre la seguridad',
 'We never ask children to buy, hold or send real bitcoin. Every activity uses play money and pretend keys only. A real wallet is only for later, set up together with a trusted grown-up.': 'Nunca '
                                                                                                                                                                                             'pedimos '
                                                                                                                                                                                             'a '
                                                                                                                                                                                             'los '
                                                                                                                                                                                             'niños '
                                                                                                                                                                                             'que '
                                                                                                                                                                                             'compren, '
                                                                                                                                                                                             'guarden '
                                                                                                                                                                                             'o '
                                                                                                                                                                                             'envíen '
                                                                                                                                                                                             'bitcoin '
                                                                                                                                                                                             'de '
                                                                                                                                                                                             'verdad. '
                                                                                                                                                                                             'Solo '
                                                                                                                                                                                             'se '
                                                                                                                                                                                             'practica '
                                                                                                                                                                                             'con '
                                                                                                                                                                                             'dinero '
                                                                                                                                                                                             'de '
                                                                                                                                                                                             'juguete '
                                                                                                                                                                                             'y '
                                                                                                                                                                                             'claves '
                                                                                                                                                                                             'inventadas. '
                                                                                                                                                                                             'Un '
                                                                                                                                                                                             'monedero '
                                                                                                                                                                                             'de '
                                                                                                                                                                                             'verdad '
                                                                                                                                                                                             'llegará '
                                                                                                                                                                                             'más '
                                                                                                                                                                                             'adelante, '
                                                                                                                                                                                             'junto '
                                                                                                                                                                                             'a '
                                                                                                                                                                                             'un '
                                                                                                                                                                                             'adulto '
                                                                                                                                                                                             'de '
                                                                                                                                                                                             'confianza.',
 'Lightning Piggy has a bag of acorns, but he really wants a kite! At the Swap Shop there is no money. A hero will only swap if they WANT what Piggy HAS.': 'Lightning '
                                                                                                                                                            'Piggy '
                                                                                                                                                            'tiene '
                                                                                                                                                            'bellotas, '
                                                                                                                                                            '¡pero '
                                                                                                                                                            'quiere '
                                                                                                                                                            'una '
                                                                                                                                                            'cometa! '
                                                                                                                                                            'En '
                                                                                                                                                            'la '
                                                                                                                                                            'tienda '
                                                                                                                                                            'del '
                                                                                                                                                            'trueque '
                                                                                                                                                            'no '
                                                                                                                                                            'hay '
                                                                                                                                                            'dinero. '
                                                                                                                                                            'Un '
                                                                                                                                                            'héroe '
                                                                                                                                                            'solo '
                                                                                                                                                            'cambia '
                                                                                                                                                            'si '
                                                                                                                                                            'QUIERE '
                                                                                                                                                            'lo '
                                                                                                                                                            'que '
                                                                                                                                                            'Piggy '
                                                                                                                                                            'TIENE.',
 '1. Meet the market': '1. Conoce el mercado',
 '2. Find the trading chain': '2. Encuentra la cadena de cambios',
 '3. Now the market uses sats!': '3. ¡Ahora el mercado usa sats!',
 'Write who Piggy swaps with, in order, and what he gets each time. Clever trick: start at the kite and work backwards! Who has the kite? What do they want?': 'Escribe '
                                                                                                                                                               'en '
                                                                                                                                                               'orden '
                                                                                                                                                               'con '
                                                                                                                                                               'quién '
                                                                                                                                                               'cambia '
                                                                                                                                                               'Piggy '
                                                                                                                                                               'y '
                                                                                                                                                               'qué '
                                                                                                                                                               'recibe '
                                                                                                                                                               'cada '
                                                                                                                                                               'vez. '
                                                                                                                                                               'Truco '
                                                                                                                                                               'inteligente: '
                                                                                                                                                               '¡empieza '
                                                                                                                                                               'por '
                                                                                                                                                               'la '
                                                                                                                                                               'cometa '
                                                                                                                                                               'y '
                                                                                                                                                               've '
                                                                                                                                                               'hacia '
                                                                                                                                                               'atrás! '
                                                                                                                                                               '¿Quién '
                                                                                                                                                               'tiene '
                                                                                                                                                               'la '
                                                                                                                                                               'cometa? '
                                                                                                                                                               '¿Qué '
                                                                                                                                                               'quiere '
                                                                                                                                                               'a '
                                                                                                                                                               'cambio?',
 'Swap with:': 'Cambia con:',
 'Piggy gets:': 'Piggy recibe:',
 'How many swaps did Piggy need?': '¿Cuántos cambios necesitó Piggy?',
 'Everyone in the market now buys and sells for sats. Lightning Piggy has 50 sats in his piggy bank, and Schifty sells the kite for 30 sats.': 'Ahora '
                                                                                                                                               'en '
                                                                                                                                               'el '
                                                                                                                                               'mercado '
                                                                                                                                               'todos '
                                                                                                                                               'compran '
                                                                                                                                               'y '
                                                                                                                                               'venden '
                                                                                                                                               'con '
                                                                                                                                               'sats. '
                                                                                                                                               'Lightning '
                                                                                                                                               'Piggy '
                                                                                                                                               'tiene '
                                                                                                                                               '50 '
                                                                                                                                               'sats '
                                                                                                                                               'en '
                                                                                                                                               'su '
                                                                                                                                               'alcancía, '
                                                                                                                                               'y '
                                                                                                                                               'Schifty '
                                                                                                                                               'vende '
                                                                                                                                               'la '
                                                                                                                                               'cometa '
                                                                                                                                               'por '
                                                                                                                                               '30 '
                                                                                                                                               'sats.',
 'a) How many trades does Piggy need now to get the kite?': 'a) ¿Cuántos pasos necesita ahora Piggy para conseguir la '
                                                            'cometa?',
 'b) Piggy buys the kite. How many sats does he have left?': 'b) Piggy compra la cometa. ¿Cuántos sats le quedan?',
 "c) Then Lightning Squirrel buys Piggy's acorns for 15 sats. How many sats does Piggy have now?": 'c) Después, '
                                                                                                   'Lightning Squirrel '
                                                                                                   'le compra las '
                                                                                                   'bellotas a Piggy '
                                                                                                   'por 15 sats. '
                                                                                                   '¿Cuántos sats '
                                                                                                   'tiene Piggy ahora?',
 'Swapping only works when BOTH of you want what the other one has, and that is rare! Sats are something everyone accepts, so one step is enough.': 'El '
                                                                                                                                                    'trueque '
                                                                                                                                                    'solo '
                                                                                                                                                    'funciona '
                                                                                                                                                    'si '
                                                                                                                                                    'CADA '
                                                                                                                                                    'UNO '
                                                                                                                                                    'quiere '
                                                                                                                                                    'lo '
                                                                                                                                                    'que '
                                                                                                                                                    'tiene '
                                                                                                                                                    'el '
                                                                                                                                                    'otro, '
                                                                                                                                                    '¡y '
                                                                                                                                                    'eso '
                                                                                                                                                    'es '
                                                                                                                                                    'raro! '
                                                                                                                                                    'Todo '
                                                                                                                                                    'el '
                                                                                                                                                    'mundo '
                                                                                                                                                    'acepta '
                                                                                                                                                    'sats, '
                                                                                                                                                    'así '
                                                                                                                                                    'que '
                                                                                                                                                    'basta '
                                                                                                                                                    'con '
                                                                                                                                                    'un '
                                                                                                                                                    'paso.',
 'If there was no money, what could your family swap to get a loaf of bread?': 'Sin dinero, ¿qué podría cambiar tu '
                                                                               'familia por una barra de pan?',
 'has': 'tiene',
 'wants': 'quiere',
 'acorns': 'bellotas',
 'kite': 'cometa',
 'carrot': 'zanahoria',
 'ball': 'pelota',
 'banana': 'plátano',
 'fish': 'pescado',
 'moon rock': 'piedra lunar',
 "2) {chain}. That is {n} swaps. Lightning Penguin is a dead end: her fish only gets Hodlnaut's moon rock, and nobody wants a moon rock.  3) a) Just 1 trade: Piggy pays with sats.  b) {s} - {p} = {l} sats  c) {l} + {q} = {t} sats": '2) '
                                                                                                                                                                                                                                        '{chain}. '
                                                                                                                                                                                                                                        'Son '
                                                                                                                                                                                                                                        '{n} '
                                                                                                                                                                                                                                        'cambios. '
                                                                                                                                                                                                                                        'Lightning '
                                                                                                                                                                                                                                        'Penguin '
                                                                                                                                                                                                                                        'es '
                                                                                                                                                                                                                                        'un '
                                                                                                                                                                                                                                        'callejón '
                                                                                                                                                                                                                                        'sin '
                                                                                                                                                                                                                                        'salida: '
                                                                                                                                                                                                                                        'con '
                                                                                                                                                                                                                                        'su '
                                                                                                                                                                                                                                        'pescado '
                                                                                                                                                                                                                                        'solo '
                                                                                                                                                                                                                                        'se '
                                                                                                                                                                                                                                        'consigue '
                                                                                                                                                                                                                                        'la '
                                                                                                                                                                                                                                        'piedra '
                                                                                                                                                                                                                                        'lunar '
                                                                                                                                                                                                                                        'de '
                                                                                                                                                                                                                                        'Hodlnaut, '
                                                                                                                                                                                                                                        'y '
                                                                                                                                                                                                                                        'nadie '
                                                                                                                                                                                                                                        'quiere '
                                                                                                                                                                                                                                        'una '
                                                                                                                                                                                                                                        'piedra '
                                                                                                                                                                                                                                        'lunar.  '
                                                                                                                                                                                                                                        '3) '
                                                                                                                                                                                                                                        'a) '
                                                                                                                                                                                                                                        'Solo '
                                                                                                                                                                                                                                        '1 '
                                                                                                                                                                                                                                        'compra: '
                                                                                                                                                                                                                                        'Piggy '
                                                                                                                                                                                                                                        'paga '
                                                                                                                                                                                                                                        'con '
                                                                                                                                                                                                                                        'sats.  '
                                                                                                                                                                                                                                        'b) '
                                                                                                                                                                                                                                        '{s} '
                                                                                                                                                                                                                                        '- '
                                                                                                                                                                                                                                        '{p} '
                                                                                                                                                                                                                                        '= '
                                                                                                                                                                                                                                        '{l} '
                                                                                                                                                                                                                                        'sats  '
                                                                                                                                                                                                                                        'c) '
                                                                                                                                                                                                                                        '{l} '
                                                                                                                                                                                                                                        '+ '
                                                                                                                                                                                                                                        '{q} '
                                                                                                                                                                                                                                        '= '
                                                                                                                                                                                                                                        '{t} '
                                                                                                                                                                                                                                        'sats',
 'Lightning Piggy earned 10 sats for chores. Spend them now, or save them for later?': 'Lightning Piggy ha ganado 10 '
                                                                                       'sats con sus tareas. ¿Los '
                                                                                       'gasta ya o los ahorra?',
 '1. Two paths': '1. Dos caminos',
 '10 sats': '10 sats',
 'Path A: Spend now': 'Camino A: Gastar ya',
 'He buys a sweet for 10 sats. Yum!': 'Compra una golosina por 10 sats. ¡Qué rica!',
 'Sats left:': 'Sats que quedan:',
 'Path B: Save for later': 'Camino B: Ahorrar para después',
 'He saves 10 sats every week.': 'Ahorra 10 sats cada semana.',
 'Week': 'Semana',
 'sats saved': 'sats ahorrados',
 'Kite: 40 sats': 'Cometa: 40 sats',
 'In week': 'En la semana',
 'he can buy it!': '¡puede comprarla!',
 '2. Would you rather...?': '2. ¿Qué prefieres...?',
 'There is no wrong answer! Tick one, then write why.': '¡No hay respuestas incorrectas! Marca una y escribe por qué.',
 '1 sticker today': '1 pegatina hoy',
 '3 stickers on Saturday': '3 pegatinas el sábado',
 'Eat 1 sunflower seed now': 'Comer 1 pipa de girasol ya',
 'Plant it and grow a sunflower full of seeds': 'Plantarla y que crezca un girasol lleno de pipas',
 '1 biscuit now': '1 galleta ahora',
 'Bake a whole tray of biscuits together later': 'Hornear luego juntos una bandeja de galletas',
 'or': 'o',
 'Because...': 'Porque...',
 "3. Lightning Squirrel's winter nuts": '3. Las nueces de invierno de Lightning Squirrel',
 'Every autumn, Lightning Squirrel finds lots of nuts. She eats some now, because she is hungry. She hides the rest in a hollow tree. When the snow comes, she has plenty to eat, and some to share!': 'Cada '
                                                                                                                                                                                                       'otoño, '
                                                                                                                                                                                                       'Lightning '
                                                                                                                                                                                                       'Squirrel '
                                                                                                                                                                                                       'encuentra '
                                                                                                                                                                                                       'muchas '
                                                                                                                                                                                                       'nueces. '
                                                                                                                                                                                                       'Se '
                                                                                                                                                                                                       'come '
                                                                                                                                                                                                       'algunas '
                                                                                                                                                                                                       'enseguida, '
                                                                                                                                                                                                       'porque '
                                                                                                                                                                                                       'tiene '
                                                                                                                                                                                                       'hambre. '
                                                                                                                                                                                                       'El '
                                                                                                                                                                                                       'resto '
                                                                                                                                                                                                       'lo '
                                                                                                                                                                                                       'esconde '
                                                                                                                                                                                                       'en '
                                                                                                                                                                                                       'un '
                                                                                                                                                                                                       'árbol '
                                                                                                                                                                                                       'hueco. '
                                                                                                                                                                                                       'Cuando '
                                                                                                                                                                                                       'llega '
                                                                                                                                                                                                       'la '
                                                                                                                                                                                                       'nieve, '
                                                                                                                                                                                                       'tiene '
                                                                                                                                                                                                       'comida '
                                                                                                                                                                                                       'de '
                                                                                                                                                                                                       'sobra, '
                                                                                                                                                                                                       '¡y '
                                                                                                                                                                                                       'hasta '
                                                                                                                                                                                                       'puede '
                                                                                                                                                                                                       'compartir!',
 'She hides 5 nuts a day for 6 days. How many nuts are in her tree?': 'Esconde 5 nueces al día durante 6 días. '
                                                                      '¿Cuántas nueces hay en su árbol?',
 '4. My savings goal': '4. Mi meta de ahorro',
 'Row c) is your own goal!': '¡La fila c) es tu propia meta!',
 'If I save': 'Si ahorro',
 'sats a week, I reach': 'sats a la semana, tendré',
 'sats in': 'sats en',
 'weeks.': 'semanas.',
 'Patience is a superpower! But spending on things you need or love is fine too.': '¡La paciencia es un superpoder! '
                                                                                   'Pero también está bien gastar en '
                                                                                   'cosas que necesitas o que te '
                                                                                   'encantan.',
 'What is something worth waiting for? And what is worth having right now?': '¿Por qué cosas vale la pena esperar? ¿Y '
                                                                             'qué vale la pena tener ya?',
 "1) Path A: {} sats left. Path B: week 2 = {}, week 3 = {}, week 4 = {} sats, so he can buy the kite in week {}. Both paths are fine: it's your choice!  2) Any answer is right if you say why.  3) {} x {} = {} nuts  4) a) {} / {} = {} weeks  b) {} / {} = {} weeks": '1) '
                                                                                                                                                                                                                                                                          'Camino '
                                                                                                                                                                                                                                                                          'A: '
                                                                                                                                                                                                                                                                          'quedan '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'sats. '
                                                                                                                                                                                                                                                                          'Camino '
                                                                                                                                                                                                                                                                          'B: '
                                                                                                                                                                                                                                                                          'semana '
                                                                                                                                                                                                                                                                          '2 '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{}, '
                                                                                                                                                                                                                                                                          'semana '
                                                                                                                                                                                                                                                                          '3 '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{}, '
                                                                                                                                                                                                                                                                          'semana '
                                                                                                                                                                                                                                                                          '4 '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'sats, '
                                                                                                                                                                                                                                                                          'así '
                                                                                                                                                                                                                                                                          'que '
                                                                                                                                                                                                                                                                          'puede '
                                                                                                                                                                                                                                                                          'comprar '
                                                                                                                                                                                                                                                                          'la '
                                                                                                                                                                                                                                                                          'cometa '
                                                                                                                                                                                                                                                                          'en '
                                                                                                                                                                                                                                                                          'la '
                                                                                                                                                                                                                                                                          'semana '
                                                                                                                                                                                                                                                                          '{}. '
                                                                                                                                                                                                                                                                          'Los '
                                                                                                                                                                                                                                                                          'dos '
                                                                                                                                                                                                                                                                          'caminos '
                                                                                                                                                                                                                                                                          'están '
                                                                                                                                                                                                                                                                          'bien: '
                                                                                                                                                                                                                                                                          '¡tú '
                                                                                                                                                                                                                                                                          'eliges!  '
                                                                                                                                                                                                                                                                          '2) '
                                                                                                                                                                                                                                                                          'Cualquier '
                                                                                                                                                                                                                                                                          'respuesta '
                                                                                                                                                                                                                                                                          'vale '
                                                                                                                                                                                                                                                                          'si '
                                                                                                                                                                                                                                                                          'explicas '
                                                                                                                                                                                                                                                                          'por '
                                                                                                                                                                                                                                                                          'qué.  '
                                                                                                                                                                                                                                                                          '3) '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'x '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'nueces  '
                                                                                                                                                                                                                                                                          '4) '
                                                                                                                                                                                                                                                                          'a) '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '/ '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'semanas  '
                                                                                                                                                                                                                                                                          'b) '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '/ '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'semanas',
 'Money': 'Dinero',
 'The Money Test': 'El test del dinero',
 'People have used shells, salt and even giant stones as money. Which things work best? Put a tick (✓) in a box for YES, or a cross (X) for NO.': 'La '
                                                                                                                                                  'gente '
                                                                                                                                                  'ha '
                                                                                                                                                  'usado '
                                                                                                                                                  'conchas, '
                                                                                                                                                  'sal '
                                                                                                                                                  'y '
                                                                                                                                                  'hasta '
                                                                                                                                                  'piedras '
                                                                                                                                                  'gigantes '
                                                                                                                                                  'como '
                                                                                                                                                  'dinero. '
                                                                                                                                                  '¿Qué '
                                                                                                                                                  'funciona '
                                                                                                                                                  'mejor? '
                                                                                                                                                  'Pon '
                                                                                                                                                  'una '
                                                                                                                                                  'marca '
                                                                                                                                                  '(✓) '
                                                                                                                                                  'en '
                                                                                                                                                  'la '
                                                                                                                                                  'casilla '
                                                                                                                                                  'para '
                                                                                                                                                  'SÍ '
                                                                                                                                                  'o '
                                                                                                                                                  'una '
                                                                                                                                                  'cruz '
                                                                                                                                                  '(X) '
                                                                                                                                                  'para '
                                                                                                                                                  'NO.',
 'Hard to make more': 'Difícil hacer más',
 'Lasts a long time': 'Dura mucho tiempo',
 'Quick to send far away': 'Rápido de enviar lejos',
 'Splits into small bits': 'Se divide en trocitos',
 'Apples': 'Manzanas',
 'Sand': 'Arena',
 'Seashells': 'Conchas',
 'Gold': 'Oro',
 'Paper stickers anyone can print': 'Pegatinas de papel que cualquiera puede imprimir',
 'Bitcoin': 'Bitcoin',
 'trees grow more every year, apples go rotten, they are heavy to send, and cut pieces go brown': 'los árboles dan más '
                                                                                                  'cada año, las '
                                                                                                  'manzanas se pudren, '
                                                                                                  'pesan para '
                                                                                                  'enviarlas y los '
                                                                                                  'trozos cortados se '
                                                                                                  'ponen marrones',
 'it lasts and splits into tiny grains, but beaches are full of it, so anyone can get more': 'dura y se divide en '
                                                                                             'granitos, pero las '
                                                                                             'playas están llenas de '
                                                                                             'arena, así que '
                                                                                             'cualquiera puede '
                                                                                             'conseguir más',
 'they last, but the sea keeps washing up more, and a broken shell is just broken': 'duran, pero el mar no para de '
                                                                                    'traer más, y una concha rota solo '
                                                                                    'está rota',
 'hard to dig up and it never rusts, but it is heavy to send far and hard to cut into exact tiny bits': 'cuesta mucho '
                                                                                                        'sacarlo de la '
                                                                                                        'tierra y '
                                                                                                        'nunca se '
                                                                                                        'oxida, pero '
                                                                                                        'pesa mucho '
                                                                                                        'para enviarlo '
                                                                                                        'lejos y es '
                                                                                                        'difícil '
                                                                                                        'cortarlo en '
                                                                                                        'trocitos '
                                                                                                        'exactos',
 'anyone can print more, paper tears and fades, and a cut sticker is just a ruined sticker': 'cualquiera puede '
                                                                                             'imprimir más, el papel '
                                                                                             'se rompe y se destiñe, y '
                                                                                             'una pegatina cortada es '
                                                                                             'una pegatina estropeada',
 'only 21 million ever, kept on thousands of computers, sent around the world in minutes, and splits into 100,000,000 sats': 'solo '
                                                                                                                             'habrá '
                                                                                                                             '21 '
                                                                                                                             'millones, '
                                                                                                                             'se '
                                                                                                                             'guarda '
                                                                                                                             'en '
                                                                                                                             'miles '
                                                                                                                             'de '
                                                                                                                             'computadoras, '
                                                                                                                             'se '
                                                                                                                             'envía '
                                                                                                                             'por '
                                                                                                                             'todo '
                                                                                                                             'el '
                                                                                                                             'mundo '
                                                                                                                             'en '
                                                                                                                             'minutos '
                                                                                                                             'y '
                                                                                                                             'se '
                                                                                                                             'divide '
                                                                                                                             'en '
                                                                                                                             '100.000.000 '
                                                                                                                             'sats',
 '19,500,000': '19.500.000',
 'a) 21,000,000 x 100,000,000 = 2,100,000,000,000,000 sats  b) 21,000,000 - 19,500,000 = 1,500,000 bitcoin  c) 1,500,000 x 100,000,000 = 150,000,000,000,000 sats': 'a) '
                                                                                                                                                                    '21.000.000 '
                                                                                                                                                                    'x '
                                                                                                                                                                    '100.000.000 '
                                                                                                                                                                    '= '
                                                                                                                                                                    '2.100.000.000.000.000 '
                                                                                                                                                                    'sats  '
                                                                                                                                                                    'b) '
                                                                                                                                                                    '21.000.000 '
                                                                                                                                                                    '- '
                                                                                                                                                                    '19.500.000 '
                                                                                                                                                                    '= '
                                                                                                                                                                    '1.500.000 '
                                                                                                                                                                    'bitcoins  '
                                                                                                                                                                    'c) '
                                                                                                                                                                    '1.500.000 '
                                                                                                                                                                    'x '
                                                                                                                                                                    '100.000.000 '
                                                                                                                                                                    '= '
                                                                                                                                                                    '150.000.000.000.000 '
                                                                                                                                                                    'sats',
 "Lightning Lion's class earns golden stickers for being kind. Everyone loves them, because they are hard to get. Then Craig the trickster rat finds the sticker printer and prints 10,000 more!": 'En '
                                                                                                                                                                                                   'la '
                                                                                                                                                                                                   'clase '
                                                                                                                                                                                                   'de '
                                                                                                                                                                                                   'Lightning '
                                                                                                                                                                                                   'Lion '
                                                                                                                                                                                                   'se '
                                                                                                                                                                                                   'ganan '
                                                                                                                                                                                                   'pegatinas '
                                                                                                                                                                                                   'doradas '
                                                                                                                                                                                                   'por '
                                                                                                                                                                                                   'ser '
                                                                                                                                                                                                   'amables. '
                                                                                                                                                                                                   'A '
                                                                                                                                                                                                   'todos '
                                                                                                                                                                                                   'les '
                                                                                                                                                                                                   'encantan, '
                                                                                                                                                                                                   'porque '
                                                                                                                                                                                                   'son '
                                                                                                                                                                                                   'difíciles '
                                                                                                                                                                                                   'de '
                                                                                                                                                                                                   'conseguir. '
                                                                                                                                                                                                   '¡Pero '
                                                                                                                                                                                                   'entonces '
                                                                                                                                                                                                   'Craig, '
                                                                                                                                                                                                   'la '
                                                                                                                                                                                                   'rata '
                                                                                                                                                                                                   'tramposa, '
                                                                                                                                                                                                   'encuentra '
                                                                                                                                                                                                   'la '
                                                                                                                                                                                                   'impresora '
                                                                                                                                                                                                   'de '
                                                                                                                                                                                                   'pegatinas '
                                                                                                                                                                                                   'e '
                                                                                                                                                                                                   'imprime '
                                                                                                                                                                                                   '10.000 '
                                                                                                                                                                                                   'más!',
 'If anyone could print more golden stickers, would they still be special? Why?': 'Si cualquiera pudiera imprimir más '
                                                                                  'pegatinas doradas, ¿seguirían '
                                                                                  'siendo especiales? ¿Por qué?',
 'Bitcoin is different: there will only ever be 21 million bitcoin, and nobody can print more, not even Satoshi! Thousands of computers all over the world check the rules.': 'Bitcoin '
                                                                                                                                                                              'es '
                                                                                                                                                                              'diferente: '
                                                                                                                                                                              'nunca '
                                                                                                                                                                              'habrá '
                                                                                                                                                                              'más '
                                                                                                                                                                              'de '
                                                                                                                                                                              '21 '
                                                                                                                                                                              'millones '
                                                                                                                                                                              'de '
                                                                                                                                                                              'bitcoins, '
                                                                                                                                                                              'y '
                                                                                                                                                                              'nadie '
                                                                                                                                                                              'puede '
                                                                                                                                                                              'imprimir '
                                                                                                                                                                              'más, '
                                                                                                                                                                              '¡ni '
                                                                                                                                                                              'siquiera '
                                                                                                                                                                              'Satoshi! '
                                                                                                                                                                              'Miles '
                                                                                                                                                                              'de '
                                                                                                                                                                              'computadoras '
                                                                                                                                                                              'de '
                                                                                                                                                                              'todo '
                                                                                                                                                                              'el '
                                                                                                                                                                              'mundo '
                                                                                                                                                                              'comprueban '
                                                                                                                                                                              'las '
                                                                                                                                                                              'reglas.',
 'a) 1 bitcoin = 100,000,000 sats. How many sats will there ever be? (21,000,000 x 100,000,000)': 'a) 1 bitcoin = '
                                                                                                  '100.000.000 sats. '
                                                                                                  '¿Cuántos sats habrá '
                                                                                                  'en total? '
                                                                                                  '(21.000.000 x '
                                                                                                  '100.000.000)',
 'b) Imagine {} bitcoin have been found so far. How many are still left to find?': 'b) Imagina que ya se han '
                                                                                   'encontrado {} bitcoins. ¿Cuántos '
                                                                                   'quedan por encontrar?',
 'c) How many sats are in the bitcoin still left to find?': 'c) ¿Cuántos sats son los bitcoins que quedan por '
                                                            'encontrar?',
 'If you were stuck on a desert island, what would you use as money? Which boxes of the Money Test would it tick?': 'Si '
                                                                                                                    'estuvieras '
                                                                                                                    'en '
                                                                                                                    'una '
                                                                                                                    'isla '
                                                                                                                    'desierta, '
                                                                                                                    '¿qué '
                                                                                                                    'usarías '
                                                                                                                    'como '
                                                                                                                    'dinero? '
                                                                                                                    '¿Qué '
                                                                                                                    'casillas '
                                                                                                                    'del '
                                                                                                                    'test '
                                                                                                                    'del '
                                                                                                                    'dinero '
                                                                                                                    'marcaría?',
 '1) The boxes in order: hard to make more / lasts a long time / quick to send far / splits into small bits. ': '1) '
                                                                                                                'Las '
                                                                                                                'casillas '
                                                                                                                'en '
                                                                                                                'orden: '
                                                                                                                'difícil '
                                                                                                                'de '
                                                                                                                'hacer '
                                                                                                                'más / '
                                                                                                                'dura '
                                                                                                                'mucho '
                                                                                                                'tiempo '
                                                                                                                '/ '
                                                                                                                'rápido '
                                                                                                                'de '
                                                                                                                'enviar '
                                                                                                                'lejos '
                                                                                                                '/ se '
                                                                                                                'divide '
                                                                                                                'en '
                                                                                                                'trocitos. ',
 'Some boxes are tricky: if you can explain a different answer, that counts too. The reasons matter most!': 'Algunas '
                                                                                                            'casillas '
                                                                                                            'son '
                                                                                                            'difíciles: '
                                                                                                            'si puedes '
                                                                                                            'explicar '
                                                                                                            'otra '
                                                                                                            'respuesta, '
                                                                                                            'también '
                                                                                                            'vale. ¡Lo '
                                                                                                            'que más '
                                                                                                            'importa '
                                                                                                            'son los '
                                                                                                            'motivos!',
 '  2) Any honest answer is good! If anyone can print more, they stop being special.  ': '  2) ¡Cualquier respuesta '
                                                                                         'sincera vale! Si cualquiera '
                                                                                         'puede imprimir más, dejan de '
                                                                                         'ser especiales.  ',
 'Digital signatures': 'Firmas digitales',
 'Lightning Piggy closes his letters with a seal. But tricksters copy seals! Learn how a seal works, then find out which letters Piggy really sent.': 'Lightning '
                                                                                                                                                      'Piggy '
                                                                                                                                                      'cierra '
                                                                                                                                                      'sus '
                                                                                                                                                      'cartas '
                                                                                                                                                      'con '
                                                                                                                                                      'un '
                                                                                                                                                      'sello. '
                                                                                                                                                      '¡Pero '
                                                                                                                                                      'los '
                                                                                                                                                      'tramposos '
                                                                                                                                                      'copian '
                                                                                                                                                      'sellos! '
                                                                                                                                                      'Aprende '
                                                                                                                                                      'cómo '
                                                                                                                                                      'funciona '
                                                                                                                                                      'un '
                                                                                                                                                      'sello '
                                                                                                                                                      'y '
                                                                                                                                                      'descubre '
                                                                                                                                                      'qué '
                                                                                                                                                      'cartas '
                                                                                                                                                      'envió '
                                                                                                                                                      'Piggy '
                                                                                                                                                      'de '
                                                                                                                                                      'verdad.',
 'Piggy has a secret stamp. He never shows it and never shares it. It is like a private key.': 'Piggy tiene un sello '
                                                                                               'secreto. Nunca lo '
                                                                                               'enseña y nunca lo '
                                                                                               'comparte. Es como una '
                                                                                               'clave privada.',
 'Everyone has seen what his seal print looks like. It is like a public key, so anyone can check a letter.': 'Todo el '
                                                                                                             'mundo ha '
                                                                                                             'visto '
                                                                                                             'cómo es '
                                                                                                             'la '
                                                                                                             'huella '
                                                                                                             'de su '
                                                                                                             'sello. '
                                                                                                             'Es como '
                                                                                                             'una '
                                                                                                             'clave '
                                                                                                             'pública: '
                                                                                                             'así '
                                                                                                             'cualquiera '
                                                                                                             'puede '
                                                                                                             'comprobar '
                                                                                                             'una '
                                                                                                             'carta.',
 "Bitcoin's seals are even cleverer than wax: each seal fits only its own message. If anyone changes even one word after sealing, the check fails!": 'Los '
                                                                                                                                                     'sellos '
                                                                                                                                                     'de '
                                                                                                                                                     'Bitcoin '
                                                                                                                                                     'son '
                                                                                                                                                     'aún '
                                                                                                                                                     'más '
                                                                                                                                                     'listos '
                                                                                                                                                     'que '
                                                                                                                                                     'la '
                                                                                                                                                     'cera: '
                                                                                                                                                     'cada '
                                                                                                                                                     'sello '
                                                                                                                                                     'solo '
                                                                                                                                                     'encaja '
                                                                                                                                                     'con '
                                                                                                                                                     'su '
                                                                                                                                                     'propio '
                                                                                                                                                     'mensaje. '
                                                                                                                                                     'Si '
                                                                                                                                                     'alguien '
                                                                                                                                                     'cambia '
                                                                                                                                                     'aunque '
                                                                                                                                                     'sea '
                                                                                                                                                     'una '
                                                                                                                                                     'palabra '
                                                                                                                                                     'después '
                                                                                                                                                     'de '
                                                                                                                                                     'sellar, '
                                                                                                                                                     '¡la '
                                                                                                                                                     'comprobación '
                                                                                                                                                     'falla!',
 "Piggy's public seal print": 'La huella pública de Piggy',
 'Real or fake? Check each seal print!': '¿Auténtica o falsa? ¡Comprueba cada sello!',
 "Compare each seal with Piggy's public seal print. Tick Real or Fake, and write why.": 'Compara cada sello con la '
                                                                                        'huella pública de Piggy. '
                                                                                        'Marca Auténtica o Falsa y '
                                                                                        'escribe por qué.',
 'Real': 'Auténtica',
 'Fake': 'Falsa',
 'Why?': '¿Por qué?',
 'Dear Hodlnaut, thank you for the lightning headlight! It helps me find my way.': 'Hola, Hodlnaut: ¡gracias por la '
                                                                                   'linterna frontal de rayo! Me ayuda '
                                                                                   'a encontrar el camino.',
 'Dear Schifty, OK, you can have my headlight. I will take your lump of rock.': 'Hola, Schifty: vale, te doy mi '
                                                                                'linterna frontal. Yo me quedo con tu '
                                                                                'piedra.',
 'Dear Craig, I would love to visit the nest of killer ants. See you there!': 'Hola, Craig: me encantaría visitar el '
                                                                              'nido de hormigas asesinas. ¡Nos vemos '
                                                                              'allí!',
 'Dear White Rabbit, thank you for the map! It led me to the Chamber of Answers.': 'Hola, Conejo Blanco: ¡gracias por '
                                                                                   'el mapa! Me llevó a la Cámara de '
                                                                                   'las Respuestas.',
 'Dear Torogoz, please send [10|1,000] sats to Craig for helping me.': 'Hola, Torogoz: por favor, envía [10|1.000] '
                                                                       'sats a Craig por ayudarme.',
 'Dear Hal, please tell me your secret key, so I can keep it safe for you.': 'Hola, Hal: dime tu clave secreta, por '
                                                                             'favor, y yo te la guardo bien.',
 "Secret codes hide a message. A seal proves who sent it. Bitcoin uses seals (digital signatures): payments are not hidden, but only the owner of the secret key can sign them, and everyone can check. That's why you never share your secret key or seed words.": 'Los '
                                                                                                                                                                                                                                                                    'códigos '
                                                                                                                                                                                                                                                                    'secretos '
                                                                                                                                                                                                                                                                    'esconden '
                                                                                                                                                                                                                                                                    'un '
                                                                                                                                                                                                                                                                    'mensaje. '
                                                                                                                                                                                                                                                                    'Un '
                                                                                                                                                                                                                                                                    'sello '
                                                                                                                                                                                                                                                                    'demuestra '
                                                                                                                                                                                                                                                                    'quién '
                                                                                                                                                                                                                                                                    'lo '
                                                                                                                                                                                                                                                                    'envió. '
                                                                                                                                                                                                                                                                    'Bitcoin '
                                                                                                                                                                                                                                                                    'usa '
                                                                                                                                                                                                                                                                    'sellos '
                                                                                                                                                                                                                                                                    '(firmas '
                                                                                                                                                                                                                                                                    'digitales): '
                                                                                                                                                                                                                                                                    'los '
                                                                                                                                                                                                                                                                    'pagos '
                                                                                                                                                                                                                                                                    'no '
                                                                                                                                                                                                                                                                    'están '
                                                                                                                                                                                                                                                                    'escondidos, '
                                                                                                                                                                                                                                                                    'pero '
                                                                                                                                                                                                                                                                    'solo '
                                                                                                                                                                                                                                                                    'quien '
                                                                                                                                                                                                                                                                    'tiene '
                                                                                                                                                                                                                                                                    'la '
                                                                                                                                                                                                                                                                    'clave '
                                                                                                                                                                                                                                                                    'secreta '
                                                                                                                                                                                                                                                                    'puede '
                                                                                                                                                                                                                                                                    'firmarlos, '
                                                                                                                                                                                                                                                                    'y '
                                                                                                                                                                                                                                                                    'todo '
                                                                                                                                                                                                                                                                    'el '
                                                                                                                                                                                                                                                                    'mundo '
                                                                                                                                                                                                                                                                    'puede '
                                                                                                                                                                                                                                                                    'comprobarlos. '
                                                                                                                                                                                                                                                                    'Por '
                                                                                                                                                                                                                                                                    'eso '
                                                                                                                                                                                                                                                                    'nunca '
                                                                                                                                                                                                                                                                    'debes '
                                                                                                                                                                                                                                                                    'compartir '
                                                                                                                                                                                                                                                                    'tu '
                                                                                                                                                                                                                                                                    'clave '
                                                                                                                                                                                                                                                                    'secreta '
                                                                                                                                                                                                                                                                    'ni '
                                                                                                                                                                                                                                                                    'tu '
                                                                                                                                                                                                                                                                    'frase '
                                                                                                                                                                                                                                                                    'semilla.',
 'Design your own seal!': '¡Diseña tu propio sello!',
 'Draw a picture in the middle and a secret pattern of dots around it.': 'Dibuja algo en el centro y un patrón secreto '
                                                                         'de puntos alrededor.',
 'Where have you seen a signature or a stamp used to show who sent something? Could someone copy it?': '¿Dónde has '
                                                                                                       'visto una '
                                                                                                       'firma o un '
                                                                                                       'sello que '
                                                                                                       'muestra quién '
                                                                                                       'envió algo? '
                                                                                                       '¿Podría '
                                                                                                       'alguien '
                                                                                                       'copiarlo?',
 '{}) Real.': '{}) Auténtica.',
 '{}) Fake: ': '{}) Falsa: ',
 'a dot is missing': 'falta un punto',
 'there is an extra dot': 'sobra un punto',
 'the bolt is the wrong way round': 'el rayo está al revés',
 'the seal print looks right, but "{}" was changed to "{}" after sealing, so the seal no longer fits.': 'la huella '
                                                                                                        'parece buena, '
                                                                                                        'pero «{}» se '
                                                                                                        'cambió por '
                                                                                                        '«{}» después '
                                                                                                        'de sellar, '
                                                                                                        'así que el '
                                                                                                        'sello ya no '
                                                                                                        'encaja.',
 "Only Piggy's secret stamp can make his seal, and a Bitcoin seal fits only the exact message that was sealed.": 'Solo '
                                                                                                                 'el '
                                                                                                                 'sello '
                                                                                                                 'secreto '
                                                                                                                 'de '
                                                                                                                 'Piggy '
                                                                                                                 'puede '
                                                                                                                 'hacer '
                                                                                                                 'su '
                                                                                                                 'huella, '
                                                                                                                 'y un '
                                                                                                                 'sello '
                                                                                                                 'de '
                                                                                                                 'Bitcoin '
                                                                                                                 'solo '
                                                                                                                 'encaja '
                                                                                                                 'con '
                                                                                                                 'el '
                                                                                                                 'mensaje '
                                                                                                                 'exacto '
                                                                                                                 'que '
                                                                                                                 'se '
                                                                                                                 'selló.',
 'Staying safe': 'Seguridad en internet',
 'Never share your seed words or private key!': '¡Nunca compartas tu frase semilla ni tu clave privada!',
 "Too good to be true? It's a trick!": '¿Demasiado bueno para ser verdad? ¡Es un truco!',
 "Hurry, hurry? Slow down, it's a trick!": '¿Rápido, rápido? ¡Sin prisas, es un truco!',
 'No photos, address or school for strangers!': '¡Ni fotos, ni dirección, ni escuela para desconocidos!',
 "Not sure? Don't click, ask a grown-up!": '¿Dudas? ¡No hagas clic y pregunta a un adulto!',
 'HURRY! Your piggy is LOCKED! Pay 500 sats in 5 minutes or lose ALL your sats!': '¡RÁPIDO! ¡Tu cerdito está '
                                                                                  'BLOQUEADO! ¡Paga 500 sats en 5 '
                                                                                  'minutos o perderás TODOS tus sats!',
 'Mum': 'Mamá',
 'Well done for tidying your room! I sent you 100 sats, just like we agreed.': '¡Muy bien por ordenar tu cuarto! Te he '
                                                                               'enviado 100 sats, como acordamos.',
 'Lightning Piggy help team here! Please type your 12 seed words so we can check your wallet.': '¡Equipo de ayuda de '
                                                                                                'Lightning Piggy! '
                                                                                                'Escribe tus 12 '
                                                                                                'palabras semilla y '
                                                                                                'revisamos tu '
                                                                                                'monedero.',
 "someone you don't know": 'alguien que no conoces',
 'Haha, is this YOU in this video?? Tap here to see: piggy-vid.xyz/w0w': 'Jaja, ¿¿sales TÚ en este vídeo?? Toca aquí '
                                                                         'para verlo: piggy-vid.xyz/w0w',
 "your best friend's nym": 'el nym de tu mejor amigo',
 'Good game today! Your rocket was awesome. Shall we play again on Saturday?': '¡Buena partida hoy! Tu cohete era '
                                                                               'genial. ¿Jugamos otra vez el sábado?',
 "Send me 1,000 sats and I'll send you 2,000 back! I do it for everyone!": '¡Envíame 1.000 sats y te devuelvo 2.000! '
                                                                           '¡Lo hago con todo el mundo!',
 'Grandpa': 'Abuelo',
 "See you on Sunday! I'll scan your piggy's QR code and send your birthday sats, like I promised.": '¡Hasta el '
                                                                                                    'domingo! Como te '
                                                                                                    'prometí, '
                                                                                                    'escanearé el QR '
                                                                                                    'de tu cerdito '
                                                                                                    'para tus sats de '
                                                                                                    'cumpleaños.',
 'someone you have never met': 'alguien a quien nunca has visto',
 "Hi! I'm new here. Which school do you go to? Send me a photo of you, please!": '¡Hola! Soy nuevo aquí. ¿A qué '
                                                                                 'escuela vas? ¡Mándame una foto tuya, '
                                                                                 'porfa!',
 'STOP': '¡PARA!',
 'THINK': 'PIENSA',
 'ASK': 'PREGUNTA',
 'Safe': 'Seguro',
 'Scam': 'Estafa',
 'Rule:': 'Regla:',
 '5 Safety Rules': '5 reglas de seguridad',
 'Craig the trickster rat hides behind fake nyms. Some messages below are his tricks, and some are from real family and friends. Tick Safe or Scam. For a scam, write the number of the rule it breaks.': 'La '
                                                                                                                                                                                                          'rata '
                                                                                                                                                                                                          'tramposa '
                                                                                                                                                                                                          'Craig '
                                                                                                                                                                                                          'se '
                                                                                                                                                                                                          'esconde '
                                                                                                                                                                                                          'detrás '
                                                                                                                                                                                                          'de '
                                                                                                                                                                                                          'nyms '
                                                                                                                                                                                                          'falsos. '
                                                                                                                                                                                                          'Algunos '
                                                                                                                                                                                                          'mensajes '
                                                                                                                                                                                                          'de '
                                                                                                                                                                                                          'abajo '
                                                                                                                                                                                                          'son '
                                                                                                                                                                                                          'trucos '
                                                                                                                                                                                                          'suyos, '
                                                                                                                                                                                                          'y '
                                                                                                                                                                                                          'otros '
                                                                                                                                                                                                          'son '
                                                                                                                                                                                                          'de '
                                                                                                                                                                                                          'tu '
                                                                                                                                                                                                          'familia '
                                                                                                                                                                                                          'y '
                                                                                                                                                                                                          'tus '
                                                                                                                                                                                                          'amigos '
                                                                                                                                                                                                          'de '
                                                                                                                                                                                                          'verdad. '
                                                                                                                                                                                                          'Marca '
                                                                                                                                                                                                          'Seguro '
                                                                                                                                                                                                          'o '
                                                                                                                                                                                                          'Estafa. '
                                                                                                                                                                                                          'Si '
                                                                                                                                                                                                          'es '
                                                                                                                                                                                                          'una '
                                                                                                                                                                                                          'estafa, '
                                                                                                                                                                                                          'escribe '
                                                                                                                                                                                                          'el '
                                                                                                                                                                                                          'número '
                                                                                                                                                                                                          'de '
                                                                                                                                                                                                          'la '
                                                                                                                                                                                                          'regla '
                                                                                                                                                                                                          'que '
                                                                                                                                                                                                          'rompe.',
 'Nobody real ever needs your seed words or private key: not a friend, not a helper, not a game, not a "support team". If a message asks for them, it is always a trick!': 'Nadie '
                                                                                                                                                                           'de '
                                                                                                                                                                           'verdad '
                                                                                                                                                                           'necesita '
                                                                                                                                                                           'nunca '
                                                                                                                                                                           'tu '
                                                                                                                                                                           'frase '
                                                                                                                                                                           'semilla '
                                                                                                                                                                           'ni '
                                                                                                                                                                           'tu '
                                                                                                                                                                           'clave '
                                                                                                                                                                           'privada: '
                                                                                                                                                                           'ni '
                                                                                                                                                                           'un '
                                                                                                                                                                           'amigo, '
                                                                                                                                                                           'ni '
                                                                                                                                                                           'un '
                                                                                                                                                                           'ayudante, '
                                                                                                                                                                           'ni '
                                                                                                                                                                           'un '
                                                                                                                                                                           'juego, '
                                                                                                                                                                           'ni '
                                                                                                                                                                           'un '
                                                                                                                                                                           '«equipo '
                                                                                                                                                                           'de '
                                                                                                                                                                           'soporte». '
                                                                                                                                                                           '¡Si '
                                                                                                                                                                           'un '
                                                                                                                                                                           'mensaje '
                                                                                                                                                                           'te '
                                                                                                                                                                           'las '
                                                                                                                                                                           'pide, '
                                                                                                                                                                           'siempre '
                                                                                                                                                                           'es '
                                                                                                                                                                           'un '
                                                                                                                                                                           'truco!',
 'Which grown-ups can you always ask when a message feels strange?': '¿A qué adultos puedes preguntar siempre cuando '
                                                                     'un mensaje te parece raro?',
 'Scam (rule {})': 'Estafa (regla {})',
 "All five scams were Craig in disguise! The safe messages come from people you know, don't rush you and never ask for anything secret. Your piggy's QR code only lets people pay you.": '¡Las '
                                                                                                                                                                                         'cinco '
                                                                                                                                                                                         'estafas '
                                                                                                                                                                                         'eran '
                                                                                                                                                                                         'Craig '
                                                                                                                                                                                         'disfrazado! '
                                                                                                                                                                                         'Los '
                                                                                                                                                                                         'mensajes '
                                                                                                                                                                                         'seguros '
                                                                                                                                                                                         'vienen '
                                                                                                                                                                                         'de '
                                                                                                                                                                                         'gente '
                                                                                                                                                                                         'que '
                                                                                                                                                                                         'conoces, '
                                                                                                                                                                                         'no '
                                                                                                                                                                                         'te '
                                                                                                                                                                                         'meten '
                                                                                                                                                                                         'prisa '
                                                                                                                                                                                         'y '
                                                                                                                                                                                         'nunca '
                                                                                                                                                                                         'te '
                                                                                                                                                                                         'piden '
                                                                                                                                                                                         'nada '
                                                                                                                                                                                         'secreto. '
                                                                                                                                                                                         'El '
                                                                                                                                                                                         'código '
                                                                                                                                                                                         'QR '
                                                                                                                                                                                         'de '
                                                                                                                                                                                         'tu '
                                                                                                                                                                                         'cerdito '
                                                                                                                                                                                         'solo '
                                                                                                                                                                                         'sirve '
                                                                                                                                                                                         'para '
                                                                                                                                                                                         'que '
                                                                                                                                                                                         'te '
                                                                                                                                                                                         'paguen.',
 'Bitcoin game': 'Juego de Bitcoin',
 'Miners race to add the next block of payments. Nobody can work out the winning number: they just keep trying. Race like a miner, with dice!': 'Los '
                                                                                                                                                'mineros '
                                                                                                                                                'compiten '
                                                                                                                                                'por '
                                                                                                                                                'añadir '
                                                                                                                                                'el '
                                                                                                                                                'siguiente '
                                                                                                                                                'bloque '
                                                                                                                                                'de '
                                                                                                                                                'pagos. '
                                                                                                                                                'Nadie '
                                                                                                                                                'puede '
                                                                                                                                                'calcular '
                                                                                                                                                'el '
                                                                                                                                                'número '
                                                                                                                                                'ganador: '
                                                                                                                                                'solo '
                                                                                                                                                'siguen '
                                                                                                                                                'intentándolo. '
                                                                                                                                                '¡Compite '
                                                                                                                                                'como '
                                                                                                                                                'un '
                                                                                                                                                'minero, '
                                                                                                                                                'con '
                                                                                                                                                'dados!',
 '1. How to play (2 or more miners)': '1. Cómo se juega (2 o más mineros)',
 'Block!': '¡Bloque!',
 'Every miner needs two dice and a miner name: a hero or a nym.': 'Cada minero necesita dos dados y un nombre de '
                                                                  'minero: un héroe o un nym.',
 'Shout "Roll!" All miners roll both dice at the same time. Each roll is one try, like a lottery ticket.': 'Alguien '
                                                                                                           'grita «¡A '
                                                                                                           'tirar!». '
                                                                                                           'Todos los '
                                                                                                           'mineros '
                                                                                                           'tiran sus '
                                                                                                           'dos dados '
                                                                                                           'a la vez. '
                                                                                                           'Cada '
                                                                                                           'tirada es '
                                                                                                           'un '
                                                                                                           'intento, '
                                                                                                           'como un '
                                                                                                           'billete de '
                                                                                                           'lotería.',
 'Is your total at or under the target (start with 4 or less)? You found the block! Everyone checks your dice with one quick look.': '¿Tu '
                                                                                                                                     'suma '
                                                                                                                                     'es '
                                                                                                                                     'igual '
                                                                                                                                     'o '
                                                                                                                                     'menor '
                                                                                                                                     'que '
                                                                                                                                     'el '
                                                                                                                                     'objetivo '
                                                                                                                                     '(empieza '
                                                                                                                                     'con '
                                                                                                                                     '4 '
                                                                                                                                     'o '
                                                                                                                                     'menos)? '
                                                                                                                                     '¡Has '
                                                                                                                                     'encontrado '
                                                                                                                                     'el '
                                                                                                                                     'bloque! '
                                                                                                                                     'Todos '
                                                                                                                                     'revisan '
                                                                                                                                     'tus '
                                                                                                                                     'dados '
                                                                                                                                     'con '
                                                                                                                                     'un '
                                                                                                                                     'vistazo '
                                                                                                                                     'rápido.',
 'Nobody found it? All roll again. Two winners at once? Only they keep rolling until one of them wins alone.': '¿Nadie '
                                                                                                               'lo '
                                                                                                               'encontró? '
                                                                                                               'Todos '
                                                                                                               'tiran '
                                                                                                               'otra '
                                                                                                               'vez. '
                                                                                                               '¿Dos '
                                                                                                               'ganadores '
                                                                                                               'a la '
                                                                                                               'vez? '
                                                                                                               'Solo '
                                                                                                               'ellos '
                                                                                                               'siguen '
                                                                                                               'tirando '
                                                                                                               'hasta '
                                                                                                               'que '
                                                                                                               'gane '
                                                                                                               'uno '
                                                                                                               'solo.',
 'The winner adds the block and earns the reward. Fill in the race table!': 'El ganador añade el bloque y gana el '
                                                                            'premio. ¡Rellena la tabla de la carrera!',
 'Keep a steady pace! Blocks found on the first roll again and again? Make the target 1 smaller (not below 2). A block took more than 8 rolls? Make it 1 bigger. Bitcoin does this too, every 2,016 blocks.': '¡Mantén '
                                                                                                                                                                                                              'un '
                                                                                                                                                                                                              'ritmo '
                                                                                                                                                                                                              'constante! '
                                                                                                                                                                                                              '¿Los '
                                                                                                                                                                                                              'bloques '
                                                                                                                                                                                                              'salen '
                                                                                                                                                                                                              'en '
                                                                                                                                                                                                              'la '
                                                                                                                                                                                                              'primera '
                                                                                                                                                                                                              'tirada '
                                                                                                                                                                                                              'una '
                                                                                                                                                                                                              'y '
                                                                                                                                                                                                              'otra '
                                                                                                                                                                                                              'vez? '
                                                                                                                                                                                                              'Baja '
                                                                                                                                                                                                              'el '
                                                                                                                                                                                                              'objetivo '
                                                                                                                                                                                                              '1 '
                                                                                                                                                                                                              '(no '
                                                                                                                                                                                                              'menos '
                                                                                                                                                                                                              'de '
                                                                                                                                                                                                              '2). '
                                                                                                                                                                                                              '¿Un '
                                                                                                                                                                                                              'bloque '
                                                                                                                                                                                                              'tardó '
                                                                                                                                                                                                              'más '
                                                                                                                                                                                                              'de '
                                                                                                                                                                                                              '8 '
                                                                                                                                                                                                              'tiradas? '
                                                                                                                                                                                                              'Súbelo '
                                                                                                                                                                                                              '1. '
                                                                                                                                                                                                              'Bitcoin '
                                                                                                                                                                                                              'también '
                                                                                                                                                                                                              'lo '
                                                                                                                                                                                                              'hace, '
                                                                                                                                                                                                              'cada '
                                                                                                                                                                                                              '2.016 '
                                                                                                                                                                                                              'bloques.',
 'a) How many different ways can two dice land? (6 x 6)': 'a) ¿De cuántas formas distintas pueden caer dos dados? (6 x '
                                                          '6)',
 'b) How many of those ways give a total of 4 or less? Colour them in the grid!': 'b) ¿Cuántas de esas formas suman 4 '
                                                                                  'o menos? ¡Coloréalas en la '
                                                                                  'cuadrícula!',
 'c) So about 1 roll in how many wins the block?': 'c) Entonces, ¿más o menos 1 de cada cuántas tiradas gana el '
                                                   'bloque?',
 'd) The target changes to 3 or less. How many winning ways now? Do blocks come faster or slower?': 'd) El objetivo '
                                                                                                    'cambia a 3 o '
                                                                                                    'menos. ¿Cuántas '
                                                                                                    'formas ganadoras '
                                                                                                    'hay ahora? ¿Los '
                                                                                                    'bloques llegan '
                                                                                                    'más rápido o más '
                                                                                                    'despacio?',
 'e) Hodlnaut rolls 2 pairs of dice every time, Piggy rolls 1 pair. Who is more likely to find the block? Can Piggy still win?': 'e) '
                                                                                                                                 'Hodlnaut '
                                                                                                                                 'tira '
                                                                                                                                 '2 '
                                                                                                                                 'pares '
                                                                                                                                 'de '
                                                                                                                                 'dados '
                                                                                                                                 'cada '
                                                                                                                                 'vez '
                                                                                                                                 'y '
                                                                                                                                 'Piggy '
                                                                                                                                 'tira '
                                                                                                                                 '1 '
                                                                                                                                 'par. '
                                                                                                                                 '¿Quién '
                                                                                                                                 'tiene '
                                                                                                                                 'más '
                                                                                                                                 'probabilidades '
                                                                                                                                 'de '
                                                                                                                                 'encontrar '
                                                                                                                                 'el '
                                                                                                                                 'bloque? '
                                                                                                                                 '¿Puede '
                                                                                                                                 'Piggy '
                                                                                                                                 'ganar '
                                                                                                                                 'igualmente?',
 'f) Craig shouts "Block!" with a 5 and a 2. The target is 4 or less. Is his block OK?': 'f) Craig grita «¡Bloque!» '
                                                                                         'con un 5 y un 2. El objetivo '
                                                                                         'es 4 o menos. ¿Su bloque es '
                                                                                         'válido?',
 "Real miners' computers make trillions of tries every second. The first to find a winning number adds the block. Checking it takes one quick look!": 'Los '
                                                                                                                                                      'ordenadores '
                                                                                                                                                      'de '
                                                                                                                                                      'los '
                                                                                                                                                      'mineros '
                                                                                                                                                      'hacen '
                                                                                                                                                      'billones '
                                                                                                                                                      'de '
                                                                                                                                                      'intentos '
                                                                                                                                                      'por '
                                                                                                                                                      'segundo. '
                                                                                                                                                      'El '
                                                                                                                                                      'primero '
                                                                                                                                                      'que '
                                                                                                                                                      'encuentra '
                                                                                                                                                      'un '
                                                                                                                                                      'número '
                                                                                                                                                      'ganador '
                                                                                                                                                      'añade '
                                                                                                                                                      'el '
                                                                                                                                                      'bloque. '
                                                                                                                                                      '¡Comprobarlo '
                                                                                                                                                      'es '
                                                                                                                                                      'rapidísimo!',
 'How could everyone tell that the winner was not cheating?': '¿Cómo podrían saber todos que el ganador no hizo '
                                                              'trampa?',
 'Block': 'Bloque',
 'Target': 'Objetivo',
 'Who found it? (nym or hero)': '¿Quién lo encontró? (nym o héroe)',
 'Rolls it took': 'Tiradas',
 '4 or less': '4 o menos',
 'The 36 ways to roll two dice': 'Las 36 tiradas de dos dados',
 '2. Dice detective': '2. Detective de dados',
 "1) Every race is different, so any table is right!  2) a) {} ways  b) {} ({}): the top-left corner of the grid  c) about 1 in {}  d) {} ways, so blocks come slower  e) Hodlnaut, because he makes 2 tries every time (an {} in 36 chance, Piggy's is {} in 36). But Piggy can still win: every single roll can be a winner!  f) No! {} + {} = {}, more than {}. One quick look shows it.": '1) '
                                                                                                                                                                                                                                                                                                                                                                                              'Cada '
                                                                                                                                                                                                                                                                                                                                                                                              'carrera '
                                                                                                                                                                                                                                                                                                                                                                                              'es '
                                                                                                                                                                                                                                                                                                                                                                                              'distinta, '
                                                                                                                                                                                                                                                                                                                                                                                              'así '
                                                                                                                                                                                                                                                                                                                                                                                              'que '
                                                                                                                                                                                                                                                                                                                                                                                              'cualquier '
                                                                                                                                                                                                                                                                                                                                                                                              'tabla '
                                                                                                                                                                                                                                                                                                                                                                                              'está '
                                                                                                                                                                                                                                                                                                                                                                                              'bien.  '
                                                                                                                                                                                                                                                                                                                                                                                              '2) '
                                                                                                                                                                                                                                                                                                                                                                                              'a) '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'formas  '
                                                                                                                                                                                                                                                                                                                                                                                              'b) '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              '({}): '
                                                                                                                                                                                                                                                                                                                                                                                              'la '
                                                                                                                                                                                                                                                                                                                                                                                              'esquina '
                                                                                                                                                                                                                                                                                                                                                                                              'de '
                                                                                                                                                                                                                                                                                                                                                                                              'arriba '
                                                                                                                                                                                                                                                                                                                                                                                              'a '
                                                                                                                                                                                                                                                                                                                                                                                              'la '
                                                                                                                                                                                                                                                                                                                                                                                              'izquierda '
                                                                                                                                                                                                                                                                                                                                                                                              'de '
                                                                                                                                                                                                                                                                                                                                                                                              'la '
                                                                                                                                                                                                                                                                                                                                                                                              'cuadrícula  '
                                                                                                                                                                                                                                                                                                                                                                                              'c) '
                                                                                                                                                                                                                                                                                                                                                                                              'más '
                                                                                                                                                                                                                                                                                                                                                                                              'o '
                                                                                                                                                                                                                                                                                                                                                                                              'menos '
                                                                                                                                                                                                                                                                                                                                                                                              '1 '
                                                                                                                                                                                                                                                                                                                                                                                              'de '
                                                                                                                                                                                                                                                                                                                                                                                              'cada '
                                                                                                                                                                                                                                                                                                                                                                                              '{}  '
                                                                                                                                                                                                                                                                                                                                                                                              'd) '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'formas, '
                                                                                                                                                                                                                                                                                                                                                                                              'así '
                                                                                                                                                                                                                                                                                                                                                                                              'que '
                                                                                                                                                                                                                                                                                                                                                                                              'los '
                                                                                                                                                                                                                                                                                                                                                                                              'bloques '
                                                                                                                                                                                                                                                                                                                                                                                              'llegan '
                                                                                                                                                                                                                                                                                                                                                                                              'más '
                                                                                                                                                                                                                                                                                                                                                                                              'despacio  '
                                                                                                                                                                                                                                                                                                                                                                                              'e) '
                                                                                                                                                                                                                                                                                                                                                                                              'Hodlnaut, '
                                                                                                                                                                                                                                                                                                                                                                                              'porque '
                                                                                                                                                                                                                                                                                                                                                                                              'hace '
                                                                                                                                                                                                                                                                                                                                                                                              '2 '
                                                                                                                                                                                                                                                                                                                                                                                              'intentos '
                                                                                                                                                                                                                                                                                                                                                                                              'cada '
                                                                                                                                                                                                                                                                                                                                                                                              'vez '
                                                                                                                                                                                                                                                                                                                                                                                              '(una '
                                                                                                                                                                                                                                                                                                                                                                                              'probabilidad '
                                                                                                                                                                                                                                                                                                                                                                                              'de '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'entre '
                                                                                                                                                                                                                                                                                                                                                                                              '36; '
                                                                                                                                                                                                                                                                                                                                                                                              'la '
                                                                                                                                                                                                                                                                                                                                                                                              'de '
                                                                                                                                                                                                                                                                                                                                                                                              'Piggy '
                                                                                                                                                                                                                                                                                                                                                                                              'es '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'entre '
                                                                                                                                                                                                                                                                                                                                                                                              '36). '
                                                                                                                                                                                                                                                                                                                                                                                              'Pero '
                                                                                                                                                                                                                                                                                                                                                                                              'Piggy '
                                                                                                                                                                                                                                                                                                                                                                                              'puede '
                                                                                                                                                                                                                                                                                                                                                                                              'ganar '
                                                                                                                                                                                                                                                                                                                                                                                              'igualmente: '
                                                                                                                                                                                                                                                                                                                                                                                              '¡cualquier '
                                                                                                                                                                                                                                                                                                                                                                                              'tirada '
                                                                                                                                                                                                                                                                                                                                                                                              'puede '
                                                                                                                                                                                                                                                                                                                                                                                              'ser '
                                                                                                                                                                                                                                                                                                                                                                                              'ganadora!  '
                                                                                                                                                                                                                                                                                                                                                                                              'f) '
                                                                                                                                                                                                                                                                                                                                                                                              '¡No! '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              '+ '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              '= '
                                                                                                                                                                                                                                                                                                                                                                                              '{}, '
                                                                                                                                                                                                                                                                                                                                                                                              'más '
                                                                                                                                                                                                                                                                                                                                                                                              'de '
                                                                                                                                                                                                                                                                                                                                                                                              '{}. '
                                                                                                                                                                                                                                                                                                                                                                                              'Un '
                                                                                                                                                                                                                                                                                                                                                                                              'vistazo '
                                                                                                                                                                                                                                                                                                                                                                                              'rápido '
                                                                                                                                                                                                                                                                                                                                                                                              'lo '
                                                                                                                                                                                                                                                                                                                                                                                              'demuestra.',
 'Be a miner': 'Hazte minero',
 '1. Fill your block': '1. Llena tu bloque',
 'About every 10 minutes, a miner adds a new block of payments to the chain. Today YOU are the miner! 8 slips wait in the mempool, the waiting room. Your block has room for 4. Miners keep the fees, and all slips are the same size, so they pick the highest fees. Circle your 4!': 'Más '
                                                                                                                                                                                                                                                                                       'o '
                                                                                                                                                                                                                                                                                       'menos '
                                                                                                                                                                                                                                                                                       'cada '
                                                                                                                                                                                                                                                                                       '10 '
                                                                                                                                                                                                                                                                                       'minutos, '
                                                                                                                                                                                                                                                                                       'un '
                                                                                                                                                                                                                                                                                       'minero '
                                                                                                                                                                                                                                                                                       'añade '
                                                                                                                                                                                                                                                                                       'a '
                                                                                                                                                                                                                                                                                       'la '
                                                                                                                                                                                                                                                                                       'cadena '
                                                                                                                                                                                                                                                                                       'un '
                                                                                                                                                                                                                                                                                       'bloque '
                                                                                                                                                                                                                                                                                       'nuevo '
                                                                                                                                                                                                                                                                                       'de '
                                                                                                                                                                                                                                                                                       'pagos. '
                                                                                                                                                                                                                                                                                       '¡Hoy '
                                                                                                                                                                                                                                                                                       'el '
                                                                                                                                                                                                                                                                                       'minero '
                                                                                                                                                                                                                                                                                       'eres '
                                                                                                                                                                                                                                                                                       'TÚ! '
                                                                                                                                                                                                                                                                                       '8 '
                                                                                                                                                                                                                                                                                       'papelitos '
                                                                                                                                                                                                                                                                                       'esperan '
                                                                                                                                                                                                                                                                                       'en '
                                                                                                                                                                                                                                                                                       'la '
                                                                                                                                                                                                                                                                                       'mempool, '
                                                                                                                                                                                                                                                                                       'la '
                                                                                                                                                                                                                                                                                       'sala '
                                                                                                                                                                                                                                                                                       'de '
                                                                                                                                                                                                                                                                                       'espera. '
                                                                                                                                                                                                                                                                                       'En '
                                                                                                                                                                                                                                                                                       'tu '
                                                                                                                                                                                                                                                                                       'bloque '
                                                                                                                                                                                                                                                                                       'solo '
                                                                                                                                                                                                                                                                                       'caben '
                                                                                                                                                                                                                                                                                       '4. '
                                                                                                                                                                                                                                                                                       'Las '
                                                                                                                                                                                                                                                                                       'comisiones '
                                                                                                                                                                                                                                                                                       'son '
                                                                                                                                                                                                                                                                                       'para '
                                                                                                                                                                                                                                                                                       'el '
                                                                                                                                                                                                                                                                                       'minero '
                                                                                                                                                                                                                                                                                       'y '
                                                                                                                                                                                                                                                                                       'todos '
                                                                                                                                                                                                                                                                                       'los '
                                                                                                                                                                                                                                                                                       'papelitos '
                                                                                                                                                                                                                                                                                       'ocupan '
                                                                                                                                                                                                                                                                                       'lo '
                                                                                                                                                                                                                                                                                       'mismo, '
                                                                                                                                                                                                                                                                                       'así '
                                                                                                                                                                                                                                                                                       'que '
                                                                                                                                                                                                                                                                                       'elige '
                                                                                                                                                                                                                                                                                       'las '
                                                                                                                                                                                                                                                                                       'más '
                                                                                                                                                                                                                                                                                       'altas. '
                                                                                                                                                                                                                                                                                       '¡Rodea '
                                                                                                                                                                                                                                                                                       'tus '
                                                                                                                                                                                                                                                                                       '4!',
 '{0} pays {1}': '{0} paga a {1}',
 'fee: {0} sats': 'comisión: {0} sats',
 'My block holds slips:': 'Papelitos de mi bloque:',
 'Total fees:': 'Comisiones:',
 '2. Who broke the chain?': '2. ¿Quién rompió la cadena?',
 'Each block writes down the fingerprint of the block before it: that links the blocks into a chain! Our toy fingerprint is easy: add up all the sats in the block. But Craig the trickster rat sneakily changed one slip in an old block, to get more sats...': 'Cada '
                                                                                                                                                                                                                                                                 'bloque '
                                                                                                                                                                                                                                                                 'apunta '
                                                                                                                                                                                                                                                                 'la '
                                                                                                                                                                                                                                                                 'huella '
                                                                                                                                                                                                                                                                 'del '
                                                                                                                                                                                                                                                                 'bloque '
                                                                                                                                                                                                                                                                 'anterior: '
                                                                                                                                                                                                                                                                 '¡así '
                                                                                                                                                                                                                                                                 'los '
                                                                                                                                                                                                                                                                 'bloques '
                                                                                                                                                                                                                                                                 'forman '
                                                                                                                                                                                                                                                                 'una '
                                                                                                                                                                                                                                                                 'cadena! '
                                                                                                                                                                                                                                                                 'Nuestra '
                                                                                                                                                                                                                                                                 'huella '
                                                                                                                                                                                                                                                                 'de '
                                                                                                                                                                                                                                                                 'juguete '
                                                                                                                                                                                                                                                                 'es '
                                                                                                                                                                                                                                                                 'fácil: '
                                                                                                                                                                                                                                                                 'suma '
                                                                                                                                                                                                                                                                 'todos '
                                                                                                                                                                                                                                                                 'los '
                                                                                                                                                                                                                                                                 'sats '
                                                                                                                                                                                                                                                                 'del '
                                                                                                                                                                                                                                                                 'bloque. '
                                                                                                                                                                                                                                                                 'Pero '
                                                                                                                                                                                                                                                                 'Craig, '
                                                                                                                                                                                                                                                                 'la '
                                                                                                                                                                                                                                                                 'rata '
                                                                                                                                                                                                                                                                 'tramposa, '
                                                                                                                                                                                                                                                                 'cambió '
                                                                                                                                                                                                                                                                 'a '
                                                                                                                                                                                                                                                                 'escondidas '
                                                                                                                                                                                                                                                                 'un '
                                                                                                                                                                                                                                                                 'papelito '
                                                                                                                                                                                                                                                                 'de '
                                                                                                                                                                                                                                                                 'un '
                                                                                                                                                                                                                                                                 'bloque '
                                                                                                                                                                                                                                                                 'antiguo '
                                                                                                                                                                                                                                                                 'para '
                                                                                                                                                                                                                                                                 'llevarse '
                                                                                                                                                                                                                                                                 'más '
                                                                                                                                                                                                                                                                 'sats...',
 'Block {0}': 'Bloque {0}',
 'The very first block!': '¡El primer bloque de todos!',
 'Fingerprint of block {0}: {1}': 'Huella del bloque {0}: {1}',
 'Fingerprint:': 'Huella:',
 "a) Add up each block's sats: write its fingerprint in the box.  b) Circle the broken link!": 'a) Suma los sats de '
                                                                                               'cada bloque y escribe '
                                                                                               'su huella en la '
                                                                                               'casilla.  b) ¡Rodea el '
                                                                                               'eslabón roto!',
 'c) Which slip did Craig change?': 'c) ¿Qué papelito cambió Craig?',
 'BONUS: The miner of a new block also gets brand-new bitcoin, the block reward, plus all the fees. The reward started at 50 bitcoin and halves every 210,000 blocks. Fill in the next two steps!': 'EXTRA: '
                                                                                                                                                                                                    'El '
                                                                                                                                                                                                    'minero '
                                                                                                                                                                                                    'también '
                                                                                                                                                                                                    'gana '
                                                                                                                                                                                                    'bitcoins '
                                                                                                                                                                                                    'nuevos '
                                                                                                                                                                                                    'y '
                                                                                                                                                                                                    'las '
                                                                                                                                                                                                    'comisiones. '
                                                                                                                                                                                                    'La '
                                                                                                                                                                                                    'recompensa '
                                                                                                                                                                                                    'empezó '
                                                                                                                                                                                                    'en '
                                                                                                                                                                                                    '50 '
                                                                                                                                                                                                    'bitcoins '
                                                                                                                                                                                                    'y '
                                                                                                                                                                                                    'baja '
                                                                                                                                                                                                    'a '
                                                                                                                                                                                                    'la '
                                                                                                                                                                                                    'mitad '
                                                                                                                                                                                                    'cada '
                                                                                                                                                                                                    '210.000 '
                                                                                                                                                                                                    'bloques. '
                                                                                                                                                                                                    '¡Completa '
                                                                                                                                                                                                    'los '
                                                                                                                                                                                                    'dos '
                                                                                                                                                                                                    'escalones '
                                                                                                                                                                                                    'siguientes!',
 'When would you pay a bigger fee to get into the next block, and when could you wait?': '¿Cuándo pagarías una '
                                                                                         'comisión más alta, y cuándo '
                                                                                         'podrías esperar?',
 'Change an old block and its fingerprint changes, so the next link breaks. Real fingerprints (hashes) also cover the note, so fixing that note breaks the link after it, all the way to the newest block. Thousands of computers check every link, so everyone would notice!': 'Si '
                                                                                                                                                                                                                                                                                'cambias '
                                                                                                                                                                                                                                                                                'un '
                                                                                                                                                                                                                                                                                'bloque '
                                                                                                                                                                                                                                                                                'antiguo, '
                                                                                                                                                                                                                                                                                'su '
                                                                                                                                                                                                                                                                                'huella '
                                                                                                                                                                                                                                                                                'cambia '
                                                                                                                                                                                                                                                                                'y '
                                                                                                                                                                                                                                                                                'el '
                                                                                                                                                                                                                                                                                'siguiente '
                                                                                                                                                                                                                                                                                'eslabón '
                                                                                                                                                                                                                                                                                'se '
                                                                                                                                                                                                                                                                                'rompe. '
                                                                                                                                                                                                                                                                                'Las '
                                                                                                                                                                                                                                                                                'huellas '
                                                                                                                                                                                                                                                                                'de '
                                                                                                                                                                                                                                                                                'verdad '
                                                                                                                                                                                                                                                                                '(los '
                                                                                                                                                                                                                                                                                'hashes) '
                                                                                                                                                                                                                                                                                'también '
                                                                                                                                                                                                                                                                                'incluyen '
                                                                                                                                                                                                                                                                                'la '
                                                                                                                                                                                                                                                                                'nota, '
                                                                                                                                                                                                                                                                                'así '
                                                                                                                                                                                                                                                                                'que '
                                                                                                                                                                                                                                                                                'arreglarla '
                                                                                                                                                                                                                                                                                'rompe '
                                                                                                                                                                                                                                                                                'el '
                                                                                                                                                                                                                                                                                'eslabón '
                                                                                                                                                                                                                                                                                'siguiente, '
                                                                                                                                                                                                                                                                                'y '
                                                                                                                                                                                                                                                                                'así '
                                                                                                                                                                                                                                                                                'hasta '
                                                                                                                                                                                                                                                                                'el '
                                                                                                                                                                                                                                                                                'bloque '
                                                                                                                                                                                                                                                                                'más '
                                                                                                                                                                                                                                                                                'nuevo. '
                                                                                                                                                                                                                                                                                'Miles '
                                                                                                                                                                                                                                                                                'de '
                                                                                                                                                                                                                                                                                'ordenadores '
                                                                                                                                                                                                                                                                                'revisan '
                                                                                                                                                                                                                                                                                'cada '
                                                                                                                                                                                                                                                                                'eslabón, '
                                                                                                                                                                                                                                                                                '¡así '
                                                                                                                                                                                                                                                                                'que '
                                                                                                                                                                                                                                                                                'todos '
                                                                                                                                                                                                                                                                                'se '
                                                                                                                                                                                                                                                                                'darían '
                                                                                                                                                                                                                                                                                'cuenta!',
 '1) Slips {0} (fees {1} = {2} sats). Slip {3} moves the most sats, but its fee is only {4}, so it waits for a later block.  2) a) {5}  b) The link between block {6} and block {7}: block {7} wrote down {8}, but block {6} now adds up to {9}.  c) Craig changed the slip "{10} pays {11}" in block {12}: it said {13} sats, and he made it {14}.  Bonus: {15} and {16}': '1) '
                                                                                                                                                                                                                                                                                                                                                                            'Los '
                                                                                                                                                                                                                                                                                                                                                                            'papelitos '
                                                                                                                                                                                                                                                                                                                                                                            '{0} '
                                                                                                                                                                                                                                                                                                                                                                            '(comisiones '
                                                                                                                                                                                                                                                                                                                                                                            '{1} '
                                                                                                                                                                                                                                                                                                                                                                            '= '
                                                                                                                                                                                                                                                                                                                                                                            '{2} '
                                                                                                                                                                                                                                                                                                                                                                            'sats). '
                                                                                                                                                                                                                                                                                                                                                                            'El '
                                                                                                                                                                                                                                                                                                                                                                            'papelito '
                                                                                                                                                                                                                                                                                                                                                                            '{3} '
                                                                                                                                                                                                                                                                                                                                                                            'mueve '
                                                                                                                                                                                                                                                                                                                                                                            'más '
                                                                                                                                                                                                                                                                                                                                                                            'sats, '
                                                                                                                                                                                                                                                                                                                                                                            'pero '
                                                                                                                                                                                                                                                                                                                                                                            'su '
                                                                                                                                                                                                                                                                                                                                                                            'comisión '
                                                                                                                                                                                                                                                                                                                                                                            'es '
                                                                                                                                                                                                                                                                                                                                                                            'solo '
                                                                                                                                                                                                                                                                                                                                                                            '{4}, '
                                                                                                                                                                                                                                                                                                                                                                            'así '
                                                                                                                                                                                                                                                                                                                                                                            'que '
                                                                                                                                                                                                                                                                                                                                                                            'espera '
                                                                                                                                                                                                                                                                                                                                                                            'a '
                                                                                                                                                                                                                                                                                                                                                                            'un '
                                                                                                                                                                                                                                                                                                                                                                            'bloque '
                                                                                                                                                                                                                                                                                                                                                                            'posterior.  '
                                                                                                                                                                                                                                                                                                                                                                            '2) '
                                                                                                                                                                                                                                                                                                                                                                            'a) '
                                                                                                                                                                                                                                                                                                                                                                            '{5}  '
                                                                                                                                                                                                                                                                                                                                                                            'b) '
                                                                                                                                                                                                                                                                                                                                                                            'El '
                                                                                                                                                                                                                                                                                                                                                                            'eslabón '
                                                                                                                                                                                                                                                                                                                                                                            'entre '
                                                                                                                                                                                                                                                                                                                                                                            'el '
                                                                                                                                                                                                                                                                                                                                                                            'bloque '
                                                                                                                                                                                                                                                                                                                                                                            '{6} '
                                                                                                                                                                                                                                                                                                                                                                            'y '
                                                                                                                                                                                                                                                                                                                                                                            'el '
                                                                                                                                                                                                                                                                                                                                                                            'bloque '
                                                                                                                                                                                                                                                                                                                                                                            '{7}: '
                                                                                                                                                                                                                                                                                                                                                                            'el '
                                                                                                                                                                                                                                                                                                                                                                            'bloque '
                                                                                                                                                                                                                                                                                                                                                                            '{7} '
                                                                                                                                                                                                                                                                                                                                                                            'apuntó '
                                                                                                                                                                                                                                                                                                                                                                            '{8}, '
                                                                                                                                                                                                                                                                                                                                                                            'pero '
                                                                                                                                                                                                                                                                                                                                                                            'el '
                                                                                                                                                                                                                                                                                                                                                                            'bloque '
                                                                                                                                                                                                                                                                                                                                                                            '{6} '
                                                                                                                                                                                                                                                                                                                                                                            'ahora '
                                                                                                                                                                                                                                                                                                                                                                            'suma '
                                                                                                                                                                                                                                                                                                                                                                            '{9}.  '
                                                                                                                                                                                                                                                                                                                                                                            'c) '
                                                                                                                                                                                                                                                                                                                                                                            'Craig '
                                                                                                                                                                                                                                                                                                                                                                            'cambió '
                                                                                                                                                                                                                                                                                                                                                                            'el '
                                                                                                                                                                                                                                                                                                                                                                            'papelito '
                                                                                                                                                                                                                                                                                                                                                                            '“{10} '
                                                                                                                                                                                                                                                                                                                                                                            'paga '
                                                                                                                                                                                                                                                                                                                                                                            'a '
                                                                                                                                                                                                                                                                                                                                                                            '{11}” '
                                                                                                                                                                                                                                                                                                                                                                            'del '
                                                                                                                                                                                                                                                                                                                                                                            'bloque '
                                                                                                                                                                                                                                                                                                                                                                            '{12}: '
                                                                                                                                                                                                                                                                                                                                                                            'ponía '
                                                                                                                                                                                                                                                                                                                                                                            '{13} '
                                                                                                                                                                                                                                                                                                                                                                            'sats '
                                                                                                                                                                                                                                                                                                                                                                            'y '
                                                                                                                                                                                                                                                                                                                                                                            'él '
                                                                                                                                                                                                                                                                                                                                                                            'lo '
                                                                                                                                                                                                                                                                                                                                                                            'cambió '
                                                                                                                                                                                                                                                                                                                                                                            'a '
                                                                                                                                                                                                                                                                                                                                                                            '{14}.  '
                                                                                                                                                                                                                                                                                                                                                                            'Extra: '
                                                                                                                                                                                                                                                                                                                                                                            '{15} '
                                                                                                                                                                                                                                                                                                                                                                            'y '
                                                                                                                                                                                                                                                                                                                                                                            '{16}'})
SRC += [('SCARCE_YN = ("no", "yes")', 'SCARCE_YN = ("no", "sí")'),
 ('SCARCE_UNITS = ("sats", "bitcoin", "sats")', 'SCARCE_UNITS = ("sats", "bitcoins", "sats")'),
 ('BLOCK_DEC = "."', 'BLOCK_DEC = ","')]

TR['Super-smart, Lightning hero!'] = '¡Superlisto, héroe Lightning!'
