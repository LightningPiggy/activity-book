"""German text for the Lightning Piggy book.

TR maps each English string in book.py to its German text. SRC lists bits of book.py code
(f-strings, word lists, puzzle words) that are replaced as code. build_lang.py applies both."""

TR = {
    'TALK ABOUT IT AT HOME':
        'SPRICH ZU HAUSE DARÜBER',
    'Answers (part 4)':
        'Lösungen (Teil 4)',
    'The White Rabbit':
        'Das Weiße Kaninchen',
    'Age 6+':
        'ab 6 J.',
    'Age 9+':
        'ab 9 J.',
    'Age 12+':
        'ab 12 J.',
    'Lightning Piggy · Colour, Puzzle & Learn Book':
        'Lightning Piggy · Ausmalen, Rätseln & Lernen',
    'Colour, Puzzle & Learn Book':
        'Ausmalen, Rätseln & Lernen',
    'Colouring pages · Mazes · Word searches · Sats maths':
        'Ausmalbilder · Labyrinthe · Suchrätsel · Sats-Rechnen',
    'Secret codes · Sudoku · A treasure map · and more!':
        'Geheimcodes · Sudoku · Eine Schatzkarte · und mehr!',
    'For smart savers aged 6-14':
        'Für kluge Sparer von 6 bis 14',
    'Starring the heroes of lightningpiggy.com':
        'Mit den Helden von lightningpiggy.com',
    'This book belongs to...':
        'Dieses Buch gehört...',
    'Hello, hero!':
        'Hallo, Held!',
    'My nym:':
        'Mein Nym:',
    'My favourite hero:':
        'Mein Lieblingsheld:',
    'A nym is a made-up name for the internet: no real name needed!':
        'Ein Nym ist ein erfundener Name fürs Internet, kein echter Name!',
    'Nym idea: colour + animal + lucky number, like PinkPanther21.':
        'Nym-Idee: Farbe + Tier + Glückszahl, z. B. PinkPanther21.',
    'Keep your real name, school, address and birthday out of it.':
        'Lass deinen echten Namen, Schule, Adresse und Geburtstag weg.',
    'What is Lightning Piggy?':
        'Was ist Lightning Piggy?',
    'Lightning Piggy is a real piggy bank for the digital age! It is a little screen that shows how many sats you have saved. Sats are tiny pieces of a bitcoin, and you can earn them from pocket money, homework and chores. Lightning Piggy is open source: it is built by friendly volunteers, and families can even build their own one together.':
        'Lightning Piggy ist ein echtes Sparschwein für das digitale Zeitalter! Es ist ein kleiner Bildschirm, der zeigt, wie viele Sats du gespart hast. Sats sind winzige Stücke eines Bitcoins, und du kannst sie mit Taschengeld, Hausaufgaben und Aufgaben im Haushalt verdienen. Lightning Piggy ist Open Source: Freundliche Freiwillige bauen es, und Familien können sogar zusammen ihr eigenes bauen.',
    'How to use this book':
        'So benutzt du dieses Buch',
    'Colour the heroes, solve the puzzles and learn about saving. Every puzzle shows how tricky it is:':
        'Mal die Helden aus, löse die Rätsel und lerne, wie Sparen geht. Bei jedem Rätsel siehst du, wie schwer es ist:',
    'Easy-peasy: great for ages 6 and up':
        'Kinderleicht: super ab 6 Jahren',
    'Getting tricky: great for ages 9 and up':
        'Schon kniffliger: super ab 9 Jahren',
    'Brain-buster: great for ages 12 and up':
        'Kopfnuss: super ab 12 Jahren',
    "Younger heroes can team up with a big brother, sister or grown-up for the harder ones. The answers are at the back of the book... but no peeking until you've tried!":
        'Jüngere Helden können sich bei den schweren Rätseln mit großen Geschwistern oder einem Erwachsenen zusammentun. Die Lösungen stehen hinten im Buch... aber erst gucken, wenn du es selbst versucht hast!',
    'Draw your Lightning hero avatar!':
        'Mal deinen Lightning-Helden-Avatar!',
    'Online, cypherpunks use a cartoon avatar, not a photo of their face.':
        'Im Internet nutzen Cypherpunks einen gemalten Avatar statt eines Fotos.',
    'Lightning Piggy was born on a huge, crowded farm. He and his family were packed in tight, with no room to run and play, and they were never free.':
        'Lightning Piggy kam auf einem riesigen, überfüllten Bauernhof zur Welt. Er und seine Familie lebten dicht zusammengepfercht, ohne Platz zum Rennen und Spielen, und sie waren nie frei.',
    'One night, as a truck carried him away, a massive thunderstorm rolled in. CRACK! Lightning struck the truck! The little pig ran free, and the farmer chased him into a dark forest.':
        'Eines Nachts, als ihn ein Lastwagen wegbrachte, zog ein heftiges Gewitter auf. KRACH! Der Blitz schlug in den Lastwagen ein! Das kleine Schwein kam frei, und der Bauer jagte ihn in einen dunklen Wald.',
    'To escape, he dived down a rabbit hole. He heard voices outside, so he kept on running, deeper and deeper. It turned out the hole was very deep indeed!':
        'Um zu entkommen, sprang er in einen Kaninchenbau. Draußen hörte er Stimmen, also rannte er weiter, tiefer und tiefer. Der Bau war wirklich sehr, sehr tief!',
    'Down in the dark he saw a floating figure: a space cat called Hodlnaut! Hodlnaut gave him a headlight in the shape of a lightning bolt, so that he could find the way.':
        'Unten im Dunkeln sah er eine schwebende Gestalt: eine Weltraumkatze namens Hodlnaut! Hodlnaut schenkte ihm eine Stirnlampe in Form eines Blitzes, damit er den Weg finden konnte.',
    'Next he met a golden monkey called Schifty, who tried to swap the light for a dumb lump of rock. The piggy politely said "No, thank you!" and Schifty swung away on the tree roots.':
        'Dann traf er einen goldenen Affen namens Schifty, der die Lampe gegen einen dummen Steinklumpen tauschen wollte. Das Schweinchen sagte höflich „Nein, danke!“, und Schifty schwang sich an den Baumwurzeln davon.',
    'Lost, hungry and scared, the piggy met a rat called Craig. Craig sent him the wrong way: straight towards a nest of killer ants! Uh-oh!':
        'Verirrt, hungrig und ängstlich traf das Schweinchen eine Ratte namens Craig. Craig schickte ihn in die falsche Richtung: direkt zu einem Nest voller Killerameisen! Oh nein!',
    'Luckily, an orange-eyed white rabbit who knew the hole well jumped to the rescue. She gave the piggy a map with a route to the secret Chamber of Answers.':
        'Zum Glück eilte ein weißes Kaninchen mit orangen Augen zu Hilfe, das den Bau gut kannte. Es gab dem Schweinchen eine Karte mit dem Weg zur geheimen Kammer der Antworten.',
    'Following the map, he found the Chamber of Answers, where two cypherpunks, Satoshi the owl and Hal the panther, were busy writing code.':
        'Mit der Karte fand er die Kammer der Antworten. Dort schrieben zwei Cypherpunks fleißig Code: die Eule Satoshi und der Panther Hal.',
    "They gave Lightning Piggy a brightly coloured songbird called Torogoz, to lead him out to a new world, where everyone is free to live their lives and save for their family's future.":
        'Sie gaben Lightning Piggy einen bunten Singvogel namens Torogoz. Er führte ihn hinaus in eine neue Welt, in der alle frei leben und für die Zukunft ihrer Familie sparen können.',
    "Lightning Piggy's Origin Story":
        'Wie alles begann',
    ' (part 1)':
        ' (Teil 1)',
    ' (part 2)':
        ' (Teil 2)',
    'Once upon a time...':
        'Es war einmal...',
    'The Beginning :)':
        'Der Anfang :)',
    'Read the original story at lightningpiggy.com/about/origin-story':
        'Die Originalgeschichte (Englisch) findest du auf lightningpiggy.com/about/origin-story',
    'Meet the Lightning Heroes':
        'Die Lightning-Helden',
    "Who's who":
        'Wer ist wer',
    'The Origin Story crew':
        'Die Helden der Geschichte',
    'The Lightning Family':
        'Die Lightning-Familie',
    'Friends of the Piggy':
        'Freunde von Piggy',
    'Piggy Love':
        'Piggy Love',
    'White Rabbit':
        'Kaninchen',
    'Every hero has a lightning bolt and a sign that says 21,000 sats. You can pick any of them to show on the screen of a real Lightning Piggy! (Kiki, Rufus, Toby and Ubel Owl come from our friends at Ubel Owl Studios.)':
        'Jeder Held hat einen Blitz und ein Schild mit 21.000 Sats. Du kannst jeden von ihnen auf dem Bildschirm eines echten Lightning Piggy zeigen! (Kiki, Rufus, Toby und Ubel Owl kommen von unseren Freunden bei Ubel Owl Studios.)',
    'Spot the odd one out: one hero in the Origin Story crew is a bit of a trickster. Who is it, and what did he do? (Hint: read part 2 of the story.)':
        'Wer tanzt aus der Reihe? Einer aus der Geschichte ist ein kleiner Schwindler. Wer ist es, und was hat er getan? (Tipp: Lies Teil 2 der Geschichte.)',
    'Colouring page':
        'Ausmalbild',
    'colour guide':
        'Farbvorlage',
    'Dot-to-dot':
        'Punkt-zu-Punkt',
    'Dot-to-dot Piggy':
        'Punkt-zu-Punkt-Piggy',
    'Join the dots':
        'Punkte verbinden',
    'Start at 1 and join the dots in order to find our hero. Then colour him in!':
        'Fang bei 1 an und verbinde die Punkte der Reihe nach. Wer kommt heraus? Mal ihn dann aus!',
    'Maze':
        'Labyrinth',
    'Chamber of Answers':
        'Kammer der Antworten',
    "Don't listen to Craig:":
        'Hör nicht auf Craig,',
    "there's only ONE way through!":
        'es gibt nur EINEN Weg!',
    'Match the Shadows':
        'Finde die Schatten',
    'Matching':
        'Zuordnen',
    'Each hero has lost their shadow! Draw a line from each hero to the shadow that matches.':
        'Die Helden haben ihre Schatten verloren! Zieh eine Linie von jedem Helden zum passenden Schatten.',
    'Word search':
        'Suchrätsel',
    'CRACK! Lightning strikes the truck and the piggy runs free.':
        'KRACH! Der Blitz trifft den Lastwagen, und das Schweinchen kommt frei.',
    'The piggy dives down a very deep rabbit hole.':
        'Das Schweinchen springt in einen sehr tiefen Kaninchenbau.',
    'Hodlnaut the space cat gives him a lightning-bolt headlight.':
        'Die Weltraumkatze Hodlnaut schenkt ihm eine Blitz-Stirnlampe.',
    'Craig the rat sends him the wrong way, towards the killer ants.':
        'Die Ratte Craig schickt ihn in die falsche Richtung: zu den Killerameisen.',
    'The white rabbit gives him a map to the Chamber of Answers.':
        'Das Weiße Kaninchen gibt ihm eine Karte zur Kammer der Antworten.',
    'Torogoz leads him out to a new, free world.':
        'Torogoz führt ihn hinaus in eine neue, freie Welt.',
    'Put the Story in Order':
        'Ordne die Geschichte',
    'Story time':
        'Geschichte',
    'Oh no, the story got mixed up! Write 1 to 6 in the boxes to put the pictures in the right order. Need help? Read the story at the start of the book.':
        'Oh nein, alles durcheinander! Schreib 1 bis 6 in die Kästchen, damit die Bilder in der richtigen Reihenfolge sind. Hilfe? Lies die Geschichte vorne im Buch.',
    'small tree':
        'kleiner Baum',
    'Spot the 7 Differences':
        'Finde die 7 Unterschiede',
    'Look closely':
        'Genau hinsehen',
    "These two pictures look the same... but they're not! Find 7 differences in the bottom picture and circle them.":
        'Die beiden Bilder sehen gleich aus... sind sie aber nicht! Finde 7 Unterschiede im unteren Bild und kreise sie ein.',
    'Count & Find':
        'Zählen & Finden',
    'Counting':
        'Zählen',
    'Lightning Piggy dropped his things everywhere! Count each kind and write the number in the box.':
        'Lightning Piggy hat seine Sachen überall verloren! Zähl jede Sorte und schreib die Zahl ins Kästchen.',
    'Hero Sudoku':
        'Helden-Sudoku',
    'Logic puzzle':
        'Logikrätsel',
    'Every row, every column and every thick-lined box must have each hero exactly once. Draw the missing heroes, or just write their first letter.':
        'In jeder Reihe, jeder Spalte und jedem dick umrandeten Kasten muss jeder Held genau einmal vorkommen. Mal die fehlenden Helden oder schreib nur ihren Anfangsbuchstaben.',
    'Warm-up: 4 x 4':
        'Zum Start: 4 x 4',
    'Uses only Piggy, Hodlnaut, the White Rabbit and Satoshi.\n\nTip: look for a row or column that is missing just one hero!':
        'Nur mit Piggy, Hodlnaut, dem Weißen Kaninchen und Satoshi.\n\nTipp: Such eine Reihe oder Spalte, in der nur ein Held fehlt!',
    'Challenge: 6 x 6':
        'Für Profis: 6 x 6',
    'Uses all six heroes. The thick boxes are 2 rows tall and 3 columns wide.':
        'Mit allen sechs Helden. Die dicken Kästen sind 2 Reihen hoch und 3 Spalten breit.',
    'Sats Maths: Count & Add':
        'Sats-Rechnen: Zählen & Addieren',
    'Maths':
        'Rechnen',
    'A sat is a tiny piece of a bitcoin. On this page, each coin is worth 1 sat.':
        'Ein Sat ist ein winziges Stück eines Bitcoins. Auf dieser Seite ist jede Münze 1 Sat wert.',
    '1. How many sats in each piggy bank?':
        '1. Wie viele Sats sind in jedem Sparschwein?',
    '2. Story sums':
        '2. Rechengeschichten',
    'Lightning Piggy has 5 sats. Hodlnaut gives him 3 more. How many sats does he have now?':
        'Lightning Piggy hat 5 Sats. Hodlnaut schenkt ihm 3 dazu. Wie viele Sats hat er jetzt?',
    'The White Rabbit had 9 sats. She spent 4 sats on a carrot. How many sats are left?':
        'Das Weiße Kaninchen hatte 9 Sats. Es gab 4 Sats für eine Möhre aus. Wie viele Sats sind übrig?',
    'Torogoz saves 2 sats every day. How many sats has she saved after 5 days?':
        'Torogoz spart jeden Tag 2 Sats. Wie viele Sats hat er nach 5 Tagen gespart?',
    'Lightning Dino found 10 sats and shared them equally with Lightning Lion. How many sats did each one get?':
        'Lightning Dino fand 10 Sats und teilte sie gerecht mit Lightning Lion. Wie viele Sats bekam jeder?',
    'Tidy your room':
        'Zimmer aufräumen',
    'Feed the cat':
        'Katze füttern',
    'Do your homework':
        'Hausaufgaben machen',
    'Wash the dishes':
        'Abwaschen',
    'Sats Maths: Chores for Sats':
        'Sats-Rechnen: Helfen für Sats',
    "Lots of families use Lightning Piggy to pay sats for helping at home. Here is the Lightning Piggy family's chore list:":
        'Viele Familien zahlen mit Lightning Piggy Sats fürs Helfen zu Hause. Hier ist die Aufgabenliste der Familie Lightning Piggy:',
    'Chore':
        'Aufgabe',
    'Reward':
        'Belohnung',
    'a) Lightning Piggy tidied his room and fed the cat. How many sats did he earn?':
        'a) Lightning Piggy hat sein Zimmer aufgeräumt und die Katze gefüttert. Wie viele Sats hat er verdient?',
    'b) Lightning Penguin did her homework 3 times this week. How many sats is that?':
        'b) Lightning Penguin hat diese Woche 3-mal Hausaufgaben gemacht. Wie viele Sats sind das?',
    'c) Lightning Lion wants a book that costs 400 sats. He has 150 sats. How many more does he need?':
        'c) Lightning Lion möchte ein Buch für 400 Sats. Er hat 150 Sats. Wie viele fehlen ihm noch?',
    'd) The White Rabbit washed the dishes every day for a whole week. How many sats did she earn?':
        'd) Das Weiße Kaninchen hat eine ganze Woche lang jeden Tag abgewaschen. Wie viele Sats hat es verdient?',
    'e) Which earns more: tidying your room 2 times, or feeding the cat 5 times? Explain!':
        'e) Was bringt mehr: 2-mal Zimmer aufräumen oder 5-mal die Katze füttern? Erklär, warum!',
    'f) Hodlnaut earned 240 sats and saved half of them. How many sats did Hodlnaut save?':
        'f) Hodlnaut hat 240 Sats verdient und die Hälfte gespart. Wie viele Sats hat Hodlnaut gespart?',
    'Sats Maths: Big Numbers':
        'Sats-Rechnen: Große Zahlen',
    "Bitcoin can be split into 100,000,000 tiny pieces called sats (short for satoshis, named after Bitcoin's mysterious creator, who used the nym Satoshi Nakamoto).":
        'Ein Bitcoin lässt sich in 100.000.000 winzige Stücke teilen, die Sats heißen (kurz für Satoshis, benannt nach dem geheimnisvollen Erfinder von Bitcoin, der den Nym Satoshi Nakamoto benutzte).',
    '1 bitcoin = 100,000,000 sats':
        '1 Bitcoin = 100.000.000 Sats',
    'a) How many sats are in half a bitcoin (0.5 BTC)?':
        'a) Wie viele Sats sind in einem halben Bitcoin (0,5 BTC)?',
    'b) How many sats are in 0.001 BTC?':
        'b) Wie viele Sats sind in 0,001 BTC?',
    "c) Every hero's sign says 21,000 sats. If 10 heroes put their sats together, how many sats is that? How much is it in BTC?":
        'c) Auf dem Schild jedes Helden stehen 21.000 Sats. Wenn 10 Helden ihre Sats zusammenlegen, wie viele Sats sind das? Wie viel ist das in BTC?',
    'd) Lightning Llama saves 1,500 sats every week. How many weeks until she has 21,000 sats?':
        'd) Lightning Llama spart jede Woche 1.500 Sats. Nach wie vielen Wochen hat es 21.000 Sats?',
    'e) Lightning Piggy gets 2,500 sats of pocket money and saves 20% of it. How many sats does he save?':
        'e) Lightning Piggy bekommt 2.500 Sats Taschengeld und spart 20 % davon. Wie viele Sats spart er?',
    'f) Imagine sending sats costs 1 sat for every 1,000 sats you send. What would it cost to send 21,000 sats?':
        'f) Stell dir vor, Senden kostet 1 Sat für je 1.000 Sats. Was kostet es, 21.000 Sats zu senden?',
    'g) Only 21,000,000 bitcoin will ever exist. If they were shared equally between 8,000,000,000 people, how many sats would each person get?':
        'g) Es wird nur 21.000.000 Bitcoin geben. Wenn man sie gerecht auf 8.000.000.000 Menschen verteilt, wie viele Sats bekommt jeder?',
    "Satoshi's Secret Codes":
        'Satoshis Geheimcodes',
    'Code breaking':
        'Codes knacken',
    'Satoshi the owl loves codes and puzzles. Crack the codes to read the secret messages!':
        'Die Eule Satoshi liebt Codes und Rätsel. Knack die Codes und lies die geheimen Botschaften!',
    'Code 1: Number code':
        'Code 1: Zahlencode',
    "Code 2: Satoshi's shift code":
        'Code 2: Satoshis Schiebecode',
    'Cypherpunks use secret codes (cryptography) to keep messages private. Bitcoin uses cryptography as a seal that proves who sent a payment (turn the page!). Here is an easy code: Satoshi moved every letter 3 steps forward in the alphabet (A became D, B became E...). To decode, find each code letter in the top row and write the letter underneath it.':
        'Cypherpunks schützen Nachrichten mit Geheimcodes (Kryptografie). Bitcoin nutzt Kryptografie als Siegel, das beweist, wer eine Zahlung geschickt hat (blätter um!). Hier ist ein leichter Code: Satoshi hat jeden Buchstaben 3 Schritte im Alphabet nach vorn geschoben (aus A wurde D, aus B wurde E...). Such jeden Code-Buchstaben in der oberen Reihe und schreib den Buchstaben darunter auf.',
    'code letter (top)  ->  real letter (bottom)':
        'Code-Buchstabe (oben)  ->  echter Buchstabe (unten)',
    'What do you think this message means? Talk about it with a grown-up!':
        'Was bedeutet diese Botschaft wohl? Sprich mit einem Erwachsenen darüber!',
    'Did you know? The very first bitcoin payment ever was sent by Satoshi Nakamoto to a cypherpunk called Hal Finney, in January 2009. Can you guess who Hal the panther is named after?':
        'Schon gewusst? Die allererste Bitcoin-Zahlung schickte Satoshi Nakamoto im Januar 2009 an einen Cypherpunk namens Hal Finney. Errätst du, nach wem der Panther Hal benannt ist?',
    'Your nym':
        'Dein Nym',
    'Your private key (nsec)':
        'Dein privater Schlüssel (nsec)',
    'Your home address':
        'Deine Adresse',
    'Your favourite hero':
        'Dein Lieblingsheld',
    'Your password':
        'Dein Passwort',
    'Your npub (your public Nostr key)':
        'Deine npub (dein öffentlicher Nostr-Schlüssel)',
    "Your seed phrase (a wallet's 12 or 24 secret words)":
        'Deine Seed-Phrase (12 oder 24 Geheimwörter)',
    'A Lightning invoice QR code, so a friend can pay you':
        'Ein Lightning-QR-Code, um Sats zu bekommen',
    'Your real name and your school':
        'Dein echter Name und deine Schule',
    'A photo of your face':
        'Ein Foto von deinem Gesicht',
    'Cypherpunk Privacy Quest':
        'Cypherpunk-Mission Privatsphäre',
    'Privacy':
        'Privatsphäre',
    'Cypherpunks write code to protect people\'s privacy and freedom, just like Satoshi and Hal in our story. In 1993 a cypherpunk called Eric Hughes wrote: "Privacy is the power to selectively reveal oneself to the world." That means YOU choose what to share, and who to share it with.':
        'Cypherpunks schreiben Code, der die Privatsphäre und Freiheit der Menschen schützt, genau wie Satoshi und Hal in unserer Geschichte. 1993 schrieb ein Cypherpunk namens Eric Hughes: „Privatsphäre ist die Macht, selbst auszuwählen, was man der Welt von sich zeigt.“ Das heißt: DU entscheidest, was du teilst und mit wem.',
    'What is a cypherpunk?':
        'Was ist ein Cypherpunk?',
    'Online: share it or keep it secret?':
        'Im Internet: teilen oder geheim halten?',
    'Tick one box for each. When in doubt, keep it secret and ask a grown-up!':
        'Kreuz bei jedem ein Kästchen an. Im Zweifel: geheim halten und einen Erwachsenen fragen!',
    'OK to share':
        'Darf ich teilen',
    'Keep secret!':
        'Geheim!',
    "Nostr is how people chat and post in the Lightning Piggy app. You don't need an email address or phone number: you get two keys instead. Your npub is like your letterbox: anyone can know it and send you notes. Your nsec is the key that opens it. Never share it with anyone! If you lose it, you cannot get your account back, so a grown-up should help you keep a backup somewhere safe.":
        'Mit Nostr chattest und postest du in der Lightning Piggy-App. Du brauchst keine E-Mail-Adresse und keine Telefonnummer, sondern bekommst zwei Schlüssel. Deine npub ist wie dein Briefkasten: Alle dürfen sie kennen und dir Nachrichten schicken. Deine nsec ist der Schlüssel, der ihn öffnet. Gib sie niemals weiter! Wenn du sie verlierst, ist dein Konto weg. Lass dir also von einem Erwachsenen helfen, eine Sicherung gut aufzubewahren.',
    'Your keys, explained':
        'Deine Schlüssel, einfach erklärt',
    'ESP32 board':
        'ESP32-Platine',
    "The tiny computer: the piggy's brain":
        'Der winzige Computer: Piggys Gehirn',
    'Screen':
        'Bildschirm',
    'Shows how many sats you have saved':
        'Zeigt, wie viele Sats du gespart hast',
    'USB-C cable':
        'USB-C-Kabel',
    'Gives the piggy power':
        'Gibt dem Schweinchen Strom',
    'Connects the piggy to the internet':
        'Verbindet es mit dem Internet',
    'Wallet':
        'Wallet',
    'Where the sats really live (the piggy only watches it)':
        'Hier wohnen die Sats (Piggy schaut nur zu)',
    'Case':
        'Gehäuse',
    'Keeps the parts safe, and makes it look like a pig!':
        'Schützt alles und sieht aus wie ein Schwein!',
    'Lightning Address or QR code':
        'Lightning-Adresse oder QR-Code',
    'Lets family and friends send you sats':
        'Familie und Freunde können dir Sats senden',
    "A friend scans your piggy's QR code":
        'Ein Freund scannt den QR-Code',
    'Sats zoom across the Lightning Network':
        'Sats sausen durchs Lightning-Netzwerk',
    'The sats land in your wallet':
        'Die Sats landen in deiner Wallet',
    "Your piggy's screen shows the new total":
        'Dein Piggy zeigt den neuen Stand',
    'How a Lightning Piggy Works':
        'So funktioniert ein Lightning Piggy',
    'Build workshop':
        'Bau-Workshop',
    'A Lightning Piggy is a tiny computer that watches a wallet and shows the sats inside. At a Group Build Workshop, builders put one together in about an hour!':
        'Ein Lightning Piggy ist ein winziger Computer, der eine Wallet beobachtet und die Sats darin anzeigt. In einem Bau-Workshop baut man eins in etwa einer Stunde zusammen!',
    '1. Match each part to its job':
        '1. Welches Teil macht was?',
    'Draw a line from each part to the job it does.':
        'Zieh eine Linie von jedem Teil zu seiner Aufgabe.',
    '2. Follow the sats!':
        '2. Folge den Sats!',
    'Number the boxes 1 to 4 to show how sats travel to your piggy.':
        'Nummeriere die Kästchen von 1 bis 4: Wie reisen die Sats zu deinem Piggy?',
    'Lightning Piggy is open source: anyone can read its code, build one and help make it better. Ask a grown-up if there is a build workshop or maker space near you!':
        'Lightning Piggy ist Open Source: Alle können den Code lesen, eins bauen und helfen, es besser zu machen. Frag einen Erwachsenen, ob es einen Bau-Workshop oder Makerspace in deiner Nähe gibt!',
    'Piggy Build Challenge':
        'Piggy-Bau-Challenge',
    'Design & build':
        'Entwerfen & bauen',
    'Design a piggy bank case for a Lightning Piggy device. You can build it from cardboard, clay or recycled things. Plan it here first!':
        'Entwirf ein Sparschwein-Gehäuse für ein Lightning Piggy. Du kannst es aus Pappe, Ton oder Recycling-Sachen bauen. Plane es zuerst hier!',
    'Front view':
        'Von vorne',
    'Side view':
        'Von der Seite',
    'My case is called:':
        'Mein Gehäuse heißt:',
    'My materials':
        'Meine Materialien',
    'Cardboard':
        'Pappe',
    'Clay':
        'Ton',
    'Recycled boxes or bottles':
        'Alte Schachteln oder Flaschen',
    'Tape and glue':
        'Klebeband und Kleber',
    'Paint':
        'Farbe',
    'Something else: ____________':
        'Etwas anderes: ____________',
    'Designer checklist':
        'Checkliste für Designer',
    'A window, so you can see the screen':
        'Ein Fenster für den Bildschirm',
    'A hole for the USB-C cable':
        'Ein Loch für das USB-C-Kabel',
    'A way to open it, to fix things':
        'Man kann es zum Reparieren öffnen',
    'Strong enough to carry':
        'Stabil genug zum Tragen',
    'A lightning bolt somewhere!':
        'Irgendwo ein Blitz!',
    'It looks like a hero':
        'Es sieht aus wie ein Held',
    'Ask a grown-up to help with scissors and glue. If you share a photo of your build online, show the piggy, not your face or your home!':
        'Lass dir von einem Erwachsenen mit Schere und Kleber helfen. Wenn du ein Foto online teilst, zeig das Piggy, nicht dein Gesicht oder dein Zuhause!',
    'Piggy Pips: Randomness Lab':
        'Piggy Pips: Zufallslabor',
    'Bitcoin keys':
        'Bitcoin-Schlüssel',
    "A Bitcoin key starts with a secret number that nobody can guess. At the Piggy Pips workshop, smart savers make one by drawing words from a bowl. Let's try with a coin!":
        'Ein Bitcoin-Schlüssel beginnt mit einer geheimen Zahl, die niemand erraten kann. Im Piggy-Pips-Workshop ziehen kluge Sparer dafür Wörter aus einer Schüssel. Probieren wir es mit einer Münze!',
    '1. Flip a coin 24 times':
        '1. Wirf 24-mal eine Münze',
    'Write H for heads or T for tails. Never pick the side you like: let the coin decide!':
        'Schreib K für Kopf oder Z für Zahl. Such dir nie eine Seite aus: Die Münze entscheidet!',
    'Heads:':
        'Kopf:',
    'Tails:':
        'Zahl:',
    'Did you get exactly 12 each? Why not?':
        'Hast du genau 12 von jedem? Warum nicht?',
    '2. Make a practice secret':
        '2. Mach ein Übungs-Geheimnis',
    'Flip 4 times for each word. Heads scores the number above the box; tails scores 0. Add up your score and find your word in the list.':
        'Wirf für jedes Wort 4-mal. Kopf zählt die Zahl über dem Kästchen, Zahl zählt 0. Rechne alles zusammen und such dein Wort in der Liste.',
    'PRACTICE ONLY! This is a game. Never use words from this book, or words made while other people are watching, for a real wallet. A real Bitcoin seed is made alone, with a trusted grown-up, and is never typed into a phone, a computer or a website.':
        'NUR ZUM ÜBEN! Das ist ein Spiel. Nimm für eine echte Wallet nie Wörter aus diesem Buch oder Wörter, bei denen andere zugeschaut haben. Eine echte Seed-Phrase macht man allein mit einem Erwachsenen, dem man vertraut, und tippt sie nie in ein Handy, einen Computer oder eine Website.',
    '3. Mind-blowing maths':
        '3. Mathe zum Staunen',
    'a) With 16 words, how many different 2-word secrets can you make? (16 x 16)':
        'a) 16 Wörter: Wie viele Geheimnisse aus 2 Wörtern gibt es? (16 x 16)',
    'b) How many different 3-word secrets?':
        'b) Wie viele aus 3 Wörtern?',
    'c) Each real Bitcoin word is like 11 coin flips. How many flips for 11 words?':
        'c) Ein Bitcoin-Wort ist wie 11 Münzwürfe. Wie viele Würfe sind 11 Wörter?',
    "Bitcoin's Magic Numbers":
        'Die Zauberzahlen von Bitcoin',
    'Bitcoin runs on a few clever numbers that never change. Nobody is in charge of them: not a king, not a bank, not a president. Work them out!':
        'Bitcoin läuft mit ein paar schlauen Zahlen, die sich nie ändern. Niemand bestimmt über sie: kein König, keine Bank, kein Präsident. Rechne sie aus!',
    "1. Bitcoin's heartbeat":
        '1. Der Herzschlag von Bitcoin',
    'All over the world, a new block of Bitcoin payments is added about every 10 minutes, day and night.':
        'Auf der ganzen Welt kommt etwa alle 10 Minuten ein neuer Block Bitcoin-Zahlungen dazu, Tag und Nacht.',
    'a) How many blocks in one hour?':
        'a) Wie viele Blöcke in einer Stunde?',
    'b) How many blocks in one day? (24 hours)':
        'b) Wie viele Blöcke an einem Tag? (24 Stunden)',
    'c) How many blocks in two weeks? (14 days)':
        'c) Wie viele Blöcke in zwei Wochen? (14 Tage)',
    "Your answer to c) is special: every two weeks, Bitcoin checks itself and makes its puzzle harder or easier, to keep the heartbeat steady. A thermostat with nobody's hand on the dial!":
        'Deine Antwort bei c) ist besonders: Alle zwei Wochen macht Bitcoin sein Rätsel schwerer oder leichter, damit der Herzschlag gleich bleibt. Ein Thermostat, an dem niemand dreht!',
    '2. The halving staircase':
        '2. Die Halbierungstreppe',
    'Miners who add a block earn new bitcoin. Every 210,000 blocks (about 4 years) that reward is cut in half. Fill in the steps!':
        'Miner, die einen Block anhängen, verdienen neue Bitcoin. Alle 210.000 Blöcke (etwa 4 Jahre) wird die Belohnung halbiert. Füll die Stufen aus!',
    '3. Where does 21 million come from?':
        '3. Woher kommen die 21 Millionen?',
    'Add up the staircase forever (50 + 25 + 12.5 + ...) and you get closer and closer to 100, but never past it. Each era has 210,000 blocks.':
        'Zählst du die Treppe endlos zusammen (50 + 25 + 12,5 + ...), kommst du immer näher an 100, aber nie darüber. Jede Ära hat 210.000 Blöcke.',
    'bitcoin, and not one more!':
        'Bitcoin, kein einziger mehr!',
    '4. The shrinking treasure':
        '4. Der schrumpfende Schatz',
    'In era 1, miners dug up 10,500,000 bitcoin. Each era digs up half as much as the one before.':
        'In Ära 1 schürften die Miner 10.500.000 Bitcoin. Jede Ära bringt halb so viel wie die davor.',
    'a) Era 2:':
        'a) Ära 2:',
    'b) Era 3:':
        'b) Ära 3:',
    'Did you know? A well-shuffled pack of cards is almost certainly in an order that has never existed before! Huge random numbers keep Bitcoin keys safe.':
        'Schon gewusst? Ein gut gemischtes Kartenspiel liegt fast sicher in einer Reihenfolge, die es noch nie gab! Riesige Zufallszahlen schützen Bitcoin-Schlüssel.',
    'Piglet Treasure Map':
        'Piglet-Schatzkarte',
    'Map reading':
        'Karten lesen',
    'In real life, Piglets are hidden treasure tags you can hunt for with the Lightning Piggy app. Some even hold real sats! Use the letters across the top and the numbers down the side to find each square. (C2 means column C, row 2.)':
        'Im echten Leben sind Piglets versteckte Schatz-Anhänger, die du mit der Lightning Piggy-App suchen kannst. Manche enthalten sogar echte Sats! Mit den Buchstaben oben und den Zahlen an der Seite findest du jedes Feld. (C2 heißt Spalte C, Reihe 2.)',
    '1. Draw a little piglet in each of these squares: C2, F4, A5 and E7.':
        '1. Mal ein kleines Schweinchen in jedes dieser Felder: C2, F4, A5 und E7.',
    '2. Which square is the rabbit hole in?':
        '2. In welchem Feld ist der Kaninchenbau?',
    '3. Who is waiting for you in square G2?':
        '3. Wer wartet im Feld G2 auf dich?',
    '4. Start at the rabbit hole. Go 2 squares up and 1 square left. Who do you meet?':
        '4. Starte am Kaninchenbau. Geh 2 Felder hoch und 1 Feld nach links. Wen triffst du?',
    '5. How many trees can you count on the map?':
        '5. Wie viele Bäume zählst du auf der Karte?',
    '6. Which square is the treasure chest in?':
        '6. In welchem Feld ist die Schatzkiste?',
    'Treasure hunting in real life? Always go with a grown-up, stay safe near roads and water, and never post where you live.':
        'Schatzsuche in echt? Geh immer mit einem Erwachsenen, pass an Straßen und Wasser auf und poste nie, wo du wohnst.',
    'Lightning Crossword':
        'Lightning-Kreuzworträtsel',
    'Crossword':
        'Kreuzworträtsel',
    'Use the clues to fill in the grid. Most of the answers are in the origin story!':
        'Füll das Gitter mit Hilfe der Hinweise aus. Die meisten Antworten stehen in der Geschichte!',
    'Across':
        'Waagerecht',
    'Down':
        'Senkrecht',
    'How many sats are in 1 bitcoin?':
        'Wie viele Sats sind in 1 Bitcoin?',
    'How many bitcoin will there ever be?':
        'Wie viele Bitcoin wird es je geben?',
    '21 million':
        '21 Millionen',
    'As many as people want':
        'So viele, wie man will',
    '1 billion':
        '1 Milliarde',
    'Who created Bitcoin?':
        'Wer hat Bitcoin erfunden?',
    'Someone using the nym Satoshi Nakamoto':
        'Jemand mit dem Nym Satoshi Nakamoto',
    'A big bank':
        'Eine große Bank',
    'Schifty the monkey':
        'Der Affe Schifty',
    'Where are the bitcoin of a Lightning Piggy really kept?':
        'Wo sind die Bitcoin eines Lightning Piggy wirklich gespeichert?',
    "Inside the piggy's tummy":
        'Im Bauch des Schweinchens',
    'In the wallet it is connected to':
        'In der Wallet, mit der es verbunden ist',
    'Under the bed':
        'Unter dem Bett',
    '"Not your keys, not your coins" means...':
        '„Not your keys, not your coins“ heißt...',
    'If someone else holds your keys, they really control your coins':
        'Wer deine Schlüssel hat, bestimmt in Wahrheit über deine Coins',
    'Keys are made of coins':
        'Schlüssel sind aus Münzen gemacht',
    'Never lose your house keys':
        'Verlier nie deinen Haustürschlüssel',
    'What is a nym?':
        'Was ist ein Nym?',
    "A made-up name you use online, so you don't have to share your real name":
        'Ein erfundener Name fürs Internet, damit du deinen echten Namen nicht verraten musst',
    'A kind of sandwich':
        'Eine Art Sandwich',
    'Who should you share your private key (nsec) or seed phrase with?':
        'Wem darfst du deine nsec oder Seed-Phrase verraten?',
    'Nobody, not even your best friend':
        'Niemandem, nicht mal deinem besten Freund',
    'Your best friend':
        'Deinem besten Freund',
    'Anyone who asks nicely':
        'Allen, die nett fragen',
    'On Nostr, who is in charge of your account?':
        'Wer bestimmt auf Nostr über dein Konto?',
    'You are, because you hold the keys':
        'Du, denn du hast die Schlüssel',
    'The company that made the app':
        'Die Firma, die die App gemacht hat',
    'Whoever has the most followers':
        'Wer die meisten Follower hat',
    'Lightning Piggy is "open source". That means...':
        'Lightning Piggy ist „Open Source“. Das heißt...',
    'Anyone can see, learn from and improve its code':
        'Alle können den Code ansehen, daraus lernen und ihn verbessern',
    'Its lid is always open':
        'Sein Deckel ist immer offen',
    "It's only open on Sundays":
        'Es hat nur sonntags geöffnet',
    'Smart Saver Quiz':
        'Kluger-Sparer-Quiz',
    'Quiz':
        'Quiz',
    'Tick the right answer. Some of these were in the book... and some you might need to ask a grown-up about!':
        'Kreuz die richtige Antwort an. Manches stand im Buch... und bei manchem fragst du vielleicht einen Erwachsenen!',
    'Invent Your Own Lightning Hero':
        'Erfinde deinen eigenen Helden',
    'Character Design Challenge':
        'Figuren-Design-Challenge',
    'Lightning Piggy escaped down a rabbit hole and found freedom. Invent a new hero for his story! Give it a lightning bolt, big friendly eyes and a sign that shows its sats.':
        'Lightning Piggy floh in einen Kaninchenbau und fand die Freiheit. Erfinde einen neuen Helden für seine Geschichte! Gib ihm einen Blitz, große freundliche Augen und ein Schild mit seinen Sats.',
    'Draw your hero holding this sign!':
        'Mal deinen Helden mit diesem Schild!',
    "My hero's nym:":
        'Nym meines Helden:',
    'What animal is it?':
        'Welches Tier ist es?',
    'Its superpower:':
        'Seine Superkraft:',
    'What is it saving sats for?':
        'Wofür spart er Sats?',
    'Design a Wallet Card':
        'Gestalte eine Wallet-Karte',
    'Design':
        'Design',
    "In the Lightning Piggy phone app, every wallet gets its own card design, like the Bee, the Whale and the Wise Owl. Now it's your turn to be the designer!":
        'In der Lightning Piggy-App hat jede Wallet ihr eigenes Kartendesign, zum Beispiel die Biene, den Wal und die Weise Eule. Jetzt bist du der Designer!',
    'My Wallet':
        'Meine Wallet',
    '21,000 sats':
        '21.000 Sats',
    'Designer rules: put your character on the RIGHT, so the balance on the left is easy to read. Use bold black outlines, big eyes and lots of colourful paint splatters!':
        'Designer-Regeln: Setz deine Figur nach RECHTS, damit man den Betrag links gut lesen kann. Nimm dicke schwarze Umrisse, große Augen und viele bunte Farbkleckse!',
    'Card name: ____________':
        'Name der Karte: ____________',
    'My Sats Savings Tracker':
        'Mein Sats-Sparplan',
    'Saving':
        'Sparen',
    'Saving is a superpower! Pick a goal, then colour in one coin each time you save.':
        'Sparen ist eine Superkraft! Such dir ein Ziel aus und mal jedes Mal eine Münze aus, wenn du sparst.',
    "I'm saving for:":
        'Ich spare für:',
    'Each coin =':
        'Jede Münze =',
    'My goal:':
        'Mein Ziel:',
    'Every coin brings you closer to your goal!':
        'Jede Münze bringt dich deinem Ziel näher!',
    'My chore chart':
        'Mein Helfer-Plan',
    'Mon':
        'Mo',
    'Tue':
        'Di',
    'Wed':
        'Mi',
    'Thu':
        'Do',
    'Fri':
        'Fr',
    'Sat':
        'Sa',
    'Sun':
        'So',
    'Chore (and sats)':
        'Aufgabe (und Sats)',
    'Smart Saver':
        'Kluger-Sparer-',
    'Certificate':
        'Urkunde',
    'This certificate is proudly awarded to the Lightning Hero known as':
        'Diese Urkunde geht mit Stolz an den Lightning-Helden mit dem Nym',
    '(write your nym here, not your real name)':
        '(schreib hier deinen Nym hin, nicht deinen echten Namen)',
    'for finishing the Lightning Piggy Colour, Puzzle & Learn Book. You are now an official Lightning Hero: a smart saver who knows that every sat counts!':
        'Du hast das Buch „Lightning Piggy: Ausmalen, Rätseln & Lernen“ geschafft und bist jetzt ein offizieller Lightning-Held: ein kluger Sparer, der weiß, dass jeder Sat zählt!',
    'Date (or block height!)':
        'Datum (oder Blockhöhe!)',
    'Signed with your nym':
        'Unterschrift mit deinem Nym',
    '1) Piggy 3, Penguin 6, Lion 8.  2) 5 + 3 = 8 sats; 9 - 4 = 5 sats; 2 x 5 = 10 sats; 10 / 2 = 5 sats each.':
        '1) Piggy 3, Penguin 6, Lion 8.  2) 5 + 3 = 8 Sats; 9 - 4 = 5 Sats; 2 x 5 = 10 Sats; 10 / 2 = 5 Sats für jeden.',
    'a) 50 + 20 = 70 sats  b) 3 x 100 = 300 sats  c) 400 - 150 = 250 sats  d) 7 x 30 = 210 sats  e) Neither! Both earn 100 sats (2 x 50 = 5 x 20).  f) 240 / 2 = 120 sats':
        'a) 50 + 20 = 70 Sats  b) 3 x 100 = 300 Sats  c) 400 - 150 = 250 Sats  d) 7 x 30 = 210 Sats  e) Keins! Beides bringt 100 Sats (2 x 50 = 5 x 20).  f) 240 / 2 = 120 Sats',
    'a) 50,000,000 sats  b) 100,000 sats  c) 210,000 sats = 0.0021 BTC  d) 14 weeks  e) 500 sats  f) 21 sats  g) 21,000,000 x 100,000,000 / 8,000,000,000 = 262,500 sats each':
        'a) 50.000.000 Sats  b) 100.000 Sats  c) 210.000 Sats = 0,0021 BTC  d) 14 Wochen  e) 500 Sats  f) 21 Sats  g) 21.000.000 x 100.000.000 / 8.000.000.000 = 262.500 Sats für jeden',
    '1) See the map.  2) E5  3) Satoshi  4) Hodlnaut (E5 -> E3 -> D3)  ':
        '1) Siehe Karte.  2) E5  3) Satoshi  4) Hodlnaut (E5 -> E3 -> D3)  ',
    'Top-left to bottom-right: ':
        'Von oben links nach unten rechts: ',
    'Piggy -> 3rd shadow, Hodlnaut -> 5th, Torogoz -> 4th, Satoshi -> 2nd, White Rabbit -> 1st.':
        'Piggy -> 3. Schatten, Hodlnaut -> 5., Torogoz -> 4., Satoshi -> 2., Weißes Kaninchen -> 1.',
    'The sun is orange; a cloud is missing; the small tree by the rabbit is gone; a coin is missing; there is an extra lightning bolt; the big tree is pink; the pink flower is gone.':
        'Die Sonne ist orange; eine Wolke fehlt; der kleine Baum beim Kaninchen ist weg; eine Münze fehlt; es gibt einen Blitz mehr; der große Baum ist rosa; die rosa Blume ist weg.',
    'OK to share: ':
        'Darf ich teilen: ',
    '.  Keep secret: ':
        '.  Geheim: ',
    ' (left to right).':
        ' (von links nach rechts).',
    'Craig the rat: he sent the piggy the wrong way, towards the killer ants.':
        'Die Ratte Craig: Er schickte das Schweinchen in die falsche Richtung, zu den Killerameisen.',
    'Answers (part 1)':
        'Lösungen (Teil 1)',
    "No peeking... unless you're done!":
        'Nicht spicken... außer du bist fertig!',
    'Maze: ':
        'Labyrinth: ',
    'the rabbit hole':
        'der Kaninchenbau',
    'the deep tunnels':
        'die tiefen Tunnel',
    'Word search: ':
        'Suchrätsel: ',
    "Who's the trickster?":
        'Wer ist der Schwindler?',
    'Answers (part 2)':
        'Lösungen (Teil 2)',
    'Great work, Lightning hero!':
        'Super gemacht, Lightning-Held!',
    'Answers (part 3)':
        'Lösungen (Teil 3)',
    'You did it!':
        'Geschafft!',
    'Lightning Piggy: Colour, Puzzle & Learn Book':
        'Lightning Piggy: Ausmalen, Rätseln & Lernen',
    'Made with the Lightning Piggy heroes':
        'Gemacht mit den Lightning-Piggy-Helden',
    'A colouring and activity book for smart savers aged 6-14':
        'Ein Mal- und Mitmachbuch für kluge Sparer von 6 bis 14',
    'Colour Lightning Piggy!':
        'Mal Lightning Piggy aus!',
    'Lightning Piggy is a Bitcoin piggy bank. His screen shows how many sats you have saved!':
        'Lightning Piggy ist ein Bitcoin-Sparschwein. Sein Bildschirm zeigt, wie viele Sats du gespart hast!',
    'Colour Hodlnaut!':
        'Mal Hodlnaut aus!',
    'Hodlnaut the space cat floats deep in the rabbit hole and gave Piggy a lightning-bolt headlight to find the way.':
        'Die Weltraumkatze Hodlnaut schwebt tief im Kaninchenbau und schenkte Piggy eine Blitz-Stirnlampe, damit er den Weg findet.',
    'Down the Rabbit Hole':
        'Ab in den Kaninchenbau',
    'Help Lightning Piggy find his way through the rabbit hole to the Chamber of Answers.':
        'Hilf Lightning Piggy, durch den Kaninchenbau den Weg zur Kammer der Antworten zu finden!',
    'Colour Schifty!':
        'Mal Schifty aus!',
    'Schifty the golden monkey wanted to swap Piggy\'s light for a lump of rock. Piggy politely said: "No, thank you!"':
        'Der goldene Affe Schifty wollte Piggys Lampe gegen einen Steinklumpen tauschen. Piggy sagte höflich: „Nein, danke!“',
    'Colour the White Rabbit!':
        'Mal das Weiße Kaninchen aus!',
    'The orange-eyed white rabbit knows every tunnel of the rabbit hole. She gave Piggy a map!':
        'Das Weiße Kaninchen mit den orangen Augen kennt jeden Tunnel im Kaninchenbau. Es gab Piggy eine Karte!',
    'Word Search: Easy':
        'Suchrätsel: Leicht',
    'Find the 10 words. They go across (left to right) or down (top to bottom). Tick each word when you find it!':
        'Finde die 10 Wörter. Sie stehen waagerecht (von links nach rechts) oder senkrecht (von oben nach unten). Hake jedes Wort ab, wenn du es gefunden hast!',
    'Colour Satoshi!':
        'Mal Satoshi aus!',
    "Satoshi the wise owl writes code in the Chamber of Answers. Bitcoin's creator used the nym Satoshi Nakamoto, and to this day nobody knows who they really are!":
        'Die weise Eule Satoshi schreibt Code in der Kammer der Antworten. Der Erfinder von Bitcoin nannte sich Satoshi Nakamoto, und bis heute weiß niemand, wer das wirklich ist!',
    'Colour Hal!':
        'Mal Hal aus!',
    'Hal the panther is a cypherpunk: someone who writes code to keep people private and free.':
        'Der Panther Hal ist ein Cypherpunk: jemand, der Code schreibt, damit Menschen privat und frei bleiben.',
    'The Deep, Deep Tunnels':
        'Die tiefen, tiefen Tunnel',
    'The rabbit hole goes very deep indeed! Can you find the only path to the Chamber of Answers?':
        'Der Kaninchenbau ist wirklich sehr tief! Findest du den einzigen Weg zur Kammer der Antworten?',
    'Colour Torogoz!':
        'Mal Torogoz aus!',
    "Torogoz is a real bird too! It's the national bird of El Salvador, and it led Piggy out to a new, free world.":
        'Den Torogoz gibt es wirklich! Er ist der Nationalvogel von El Salvador und führte Piggy hinaus in eine neue, freie Welt.',
    'Colour Lightning Penguin!':
        'Mal Lightning Penguin aus!',
    'Lightning Penguin was one of the very first heroes you could choose to show on a Lightning Piggy screen.':
        'Lightning Penguin war einer der allerersten Helden, die man auf dem Bildschirm eines Lightning Piggy zeigen konnte.',
    'Colour Lightning Dino!':
        'Mal Lightning Dino aus!',
    'Secret tip: tap the little lightning bolt on a Lightning Piggy screen 3 times fast, and a hidden jumping game appears!':
        'Geheimtipp: Tippe 3-mal schnell auf den kleinen Blitz auf dem Bildschirm eines Lightning Piggy, dann erscheint ein verstecktes Hüpfspiel!',
    'Colour Lightning Lion!':
        'Mal Lightning Lion aus!',
    'Lightning Lion is brave! It takes courage to save your sats instead of spending them straight away.':
        'Lightning Lion ist mutig! Es braucht Mut, seine Sats zu sparen, statt sie gleich auszugeben.',
    'Colour Lightning Llama!':
        'Mal Lightning Llama aus!',
    'Lightning Llama is calm and patient. Saving a little bit every week really adds up!':
        'Lightning Llama ist ruhig und geduldig. Wer jede Woche ein bisschen spart, hat bald eine Menge!',
    'Word Search: Brain-Buster':
        'Suchrätsel: Kopfnuss',
    'Find the 15 words. They can go across, down, diagonally... and even backwards!':
        'Finde die 15 Wörter. Sie stehen waagerecht, senkrecht, schräg... und sogar rückwärts!',
    'Colour Lightning Honey Badger!':
        'Mal Lightning Honey Badger aus!',
    'Honey badgers are famous for never giving up. Bitcoiners love them!':
        'Honigdachse sind berühmt dafür, nie aufzugeben. Bitcoiner lieben sie!',
    'Colour the Lightning Family!':
        'Mal die Lightning-Familie aus!',
    'Cluck! The chicken is a hero of the Lightning Family.':
        'Gack! Das Huhn ist ein Held der Lightning-Familie.',
    'A loyal friend who always guards the piggy bank.':
        'Ein treuer Freund, der immer das Sparschwein bewacht.',
    "Squirrels save nuts for winter. That's saving!":
        'Eichhörnchen sammeln Nüsse für den Winter. Das ist Sparen!',
    'McPiggy is Lightning Piggy in his work cap.':
        'McPiggy ist Lightning Piggy mit Arbeitsmütze.',
    'Colour the Friends!':
        'Mal die Freunde aus!',
    'Kiki is a friend from Ubel Owl Studios.':
        'Kiki ist eine Freundin von Ubel Owl Studios.',
    "Rufus is Kiki's pal from Ubel Owl Studios.":
        'Rufus ist Kikis Kumpel von Ubel Owl Studios.',
    'Toby is ready for an adventure!':
        'Toby ist bereit für ein Abenteuer!',
    'Ubel Owl gives the studio its name.':
        'Ubel Owl hat dem Studio seinen Namen gegeben.',
    'Colour Lightning Piggy Love!':
        'Mal Lightning Piggy Love aus!',
    'Thank you for colouring, puzzling and learning with the Lightning heroes. We love you!':
        'Danke, dass du mit den Lightning-Helden gemalt, gerätselt und gelernt hast. Wir haben dich lieb!',
    'Lightning Piggy - Colour, Puzzle & Learn Book.pdf':
        'Lightning Piggy - Ausmalen, Rätseln & Lernen (deutsch).pdf',
    'level':
        'Stufe',
    'blocks':
        'Blöcke',
    '21,000':
        '21.000',
    'FINISH':
        'ZIEL',
    '1,000,000':
        '1.000.000',
    '100,000,000':
        '100.000.000',
    'bitcoin':
        'Bitcoin',
    'WiFi':
        'WLAN',
    'sats:':
        'Sats:',
    '100  x  210,000  =':
        '100  x  210.000  =',
}


def de_num(n):
    """German number format: 21000 -> '21.000'."""
    return f"{n:,}".replace(",", ".")


SRC = [
    ('labels = ["bolts", "coins", "keys", "piggies", "stars"]',
     'labels = ["Blitze", "Münzen", "Schlüssel", "Schweinchen", "Sterne"]'),
    ('("easy" if name == "easy" else "tricky")', '("Leicht" if name == "easy" else "Kopfnuss")'),
    # helpers available to the generated book
    ("def shift(s, k):", "from lang_de import de_num\n\n\ndef shift(s, k):"),
    # puzzle words
    ('SUD_LETTERS = {"piggy": "P", "hodlnaut": "H", "rabbit": "R",',
     'SUD_LETTERS = {"piggy": "P", "hodlnaut": "H", "rabbit": "K",'),
    ('MSG1 = "SAVE YOUR SATS"', 'MSG1 = "SPAR DEINE SATS"'),
    ('MSG2 = "NOT YOUR KEYS, NOT YOUR COINS"', 'MSG2 = "TRAU NICHT, SIEH SELBST NACH"'),
    ('''PIP_WORDS = ["PIGGY", "BOLT", "COIN", "OWL", "MOON", "ZAP", "ACORN", "STORM",
             "HOLE", "MAP", "CAT", "RABBIT", "TREE", "KEY", "STAR", "NUT"]''',
     '''PIP_WORDS = ["FERKEL", "BLITZ", "GELD", "EULE", "MOND", "ZAP", "EICHEL", "STURM",
             "LOCH", "KARTE", "KATZE", "HASE", "BAUM", "TOR", "STERN", "NUSS"]'''),
    ('["PIGGY", "SATS", "SAVE", "OWL", "RABBIT", "BOLT", "ZAP", "COIN", "NYM", "MAP"]',
     '["SCHWEIN", "SATS", "SPAREN", "EULE", "KANINCHEN", "BLITZ", "ZAP", "KATZE", "NYM", "KARTE"]'),
    ('''["LIGHTNING", "BITCOIN", "HODLNAUT", "SATOSHI", "TOROGOZ", "SCHIFTY", "PANTHER",
                                "WALLET", "NOSTR", "PIGLET", "SAVINGS", "KEYS", "PRIVACY", "FREEDOM", "TREASURE"]''',
     '''["GEWITTER", "BITCOIN", "HODLNAUT", "SATOSHI", "TOROGOZ", "SCHIFTY", "PANTHER",
                                "WALLET", "NOSTR", "PIGLET", "ERSPARNIS", "GEHEIMNIS", "TUNNEL", "FREIHEIT", "SCHATZ"]'''),
    # crossword: German words and clues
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
    "PIGGY": "Unser rosa Held, der Sats spart",
    "SATOSHI": "Die weise Eule in der Kammer",
    "HAL": "Der Panther, der mit Satoshi codet",
    "TOROGOZ": "Singvogel, der Piggy hinausführt",
    "HODLNAUT": "Weltraumkatze mit Blitz-Lampe",
    "KANINCHEN": "Weiß, mit orangen Augen",
    "KARTE": "Das gibt das Kaninchen Piggy",
    "SATS": "Winzige Stücke eines Bitcoins",
    "BLITZ": "Er schlug in den Lastwagen ein",
    "WALLET": "Hier sind deine Bitcoin sicher",
    "SCHIFTY": "Goldener Affe, der tauschen will",
    "AMEISEN": "Craig schickte Piggy zu den Killer...",
    "CODE": "Den schreiben Satoshi und Hal",
    "NYM": "Erfundener Name fürs Internet",
}'''),
    ('c.drawString(M + 156, y - 44, "sats")', 'c.drawString(M + 156, y - 44, "Sats")'),
    ('c.drawString(M + 406, y - 44, "sats")', 'c.drawString(M + 406, y - 44, "Sats")'),
    ('c.drawRightString(M + tw - 40, ry + 11, f"{s} sats")', 'c.drawRightString(M + tw - 40, ry + 11, f"{s} Sats")'),
    # f-strings
    ('f"Word {r + 1}:"', 'f"Wort {r + 1}:"'),
    ('f"Era {i + 1}"', 'f"Ära {i + 1}"'),
    ('f"Join all {page_dots.n} dots to reveal Lightning Piggy!"',
     'f"Verbinde alle {page_dots.n} Punkte, dann siehst du Lightning Piggy!"'),
    ('''a["count"] = ", ".join(f"{v} {k if k != 'piggy' else 'piggie'}s" for k, v in COUNTS.items())''',
     '''a["count"] = ", ".join(f"{v} {DE_COUNT[k]}" for k, v in COUNTS.items())'''),
    ('''    a["codes"] = f"Code 1: {MSG1}.  Code 2: {MSG2}. It means: if someone else holds the keys to your " \\
                 f"bitcoin, they control it. Holding your own keys keeps your coins truly yours."''',
     '''    a["codes"] = (f"Code 1: {MSG1}.  Code 2: {MSG2}. Das heißt: Glaub nicht einfach anderen, prüf selbst "
                  f"nach. Bitcoiner sagen „Don't trust, verify“. Und wer deine Schlüssel hat, bestimmt über deine Coins.")'''),
    ('f"5) {len(MAP_TREES)} trees  6) H8")', 'f"5) {len(MAP_TREES)} Bäume  6) H8")'),
    ('''    a["pips"] = (f"1) Any answer is right! Random flips are rarely exactly half and half.  "
                 f"3) a) {16 * 16} b) {16 ** 3:,} c) {11 * 11} flips")''',
     '''    a["pips"] = (f"1) Jede Antwort ist richtig! Zufällige Würfe sind selten genau halb und halb.  "
                 f"3) a) {16 * 16} b) {de_num(16 ** 3)} c) {11 * 11} Würfe")'''),
    ('''    a["magic"] = (f"1) a) {60 // 10} b) {6 * 24} c) {6 * 24 * 14:,} blocks  2) 50, 25, 12.5, 6.25, 3.125  "
                  f"3) {100 * 210_000:,}  4) a) {10_500_000 // 2:,} b) {10_500_000 // 4:,} bitcoin")''',
     '''    a["magic"] = (f"1) a) {60 // 10} b) {6 * 24} c) {de_num(6 * 24 * 14)} Blöcke  2) 50; 25; 12,5; 6,25; 3,125  "
                  f"3) {de_num(100 * 210_000)}  4) a) {de_num(10_500_000 // 2)} b) {de_num(10_500_000 // 4)} Bitcoin")'''),
    ('    a = {}\n', '    a = {}\n    DE_COUNT = {"bolt": "Blitze", "coin": "Münzen", "key": "Schlüssel", "piggy": "Schweinchen", "star": "Sterne"}\n'),
]


# ---------- the newer pages (trading chain, now or later, good money, seal, scam, block race, build a block, guide)
TR.update({'For Grown-ups & Teachers': 'Für Erwachsene & Lehrkräfte',
 'A note before you start': 'Bevor es losgeht',
 "Lightning Piggy's Colour, Puzzle & Learn Book mixes colouring, puzzles and gentle learning about money and Bitcoin for smart savers aged 6-14. The heroes explain saving, trading, secret codes and how Bitcoin works through stories and games. Every page stands on its own: smart savers can start anywhere, alone or with a grown-up. The book explains how things work: it does not tell anyone what to think about money.": 'Dieses Buch verbindet Ausmalen und Rätseln mit sanftem Lernen über Geld und Bitcoin, für kluge Sparer von 6 bis 14. Die Helden erklären Sparen, Tauschen, Codes und Bitcoin mit Geschichten und Spielen. Jede Seite steht für sich: Kluge Sparer können überall anfangen, allein oder mit Erwachsenen. Das Buch erklärt, wie Dinge funktionieren, und sagt niemandem, was man über Geld denken soll.',
 'No money, no accounts, no devices needed.': 'Kein Geld, keine Konten, keine Geräte nötig.',
 'Pencils, crayons and some dice are all you need. Nothing asks for a name or personal details: the heroes use a nym.': 'Stifte, Buntstifte und ein paar Würfel reichen. Niemand wird nach Namen oder Daten gefragt: Die Helden haben einen Nym.',
 'What each part teaches': 'Was die Seiten vermitteln',
 'Pages': 'Seiten',
 'What smart savers learn': 'Was kluge Sparer lernen',
 'Age · time': 'Alter · Zeit',
 'The story and colouring pages': 'Die Geschichte und die Ausmalbilder',
 'Meet the heroes, read together, relax and colour. A calm start for every age.': 'Die Helden kennenlernen, zusammen '
                                                                                  'lesen, entspannt ausmalen. Ein '
                                                                                  'ruhiger Einstieg für jedes Alter.',
 'Dot-to-dot, matching, counting, mazes, word searches, sudoku, crossword, spot the difference, treasure map': 'Punkt-zu-Punkt, '
                                                                                                               'Schatten, '
                                                                                                               'Zählen, '
                                                                                                               'Labyrinthe, '
                                                                                                               'Suchrätsel, '
                                                                                                               'Sudoku, '
                                                                                                               'Kreuzwort, '
                                                                                                               'Fehlersuche, '
                                                                                                               'Schatzkarte',
 'Focus, counting, patience, logic, spelling and map reading.': 'Konzentration, Zählen, Geduld, Logik, Rechtschreibung '
                                                                'und Kartenlesen.',
 'Counting and adding with sats, earning sats by helping at home, and big numbers: 1 bitcoin = 100,000,000 sats.': 'Zählen '
                                                                                                                   'und '
                                                                                                                   'Addieren '
                                                                                                                   'mit '
                                                                                                                   'Sats, '
                                                                                                                   'Sats '
                                                                                                                   'fürs '
                                                                                                                   'Helfen '
                                                                                                                   'zu '
                                                                                                                   'Hause, '
                                                                                                                   'große '
                                                                                                                   'Zahlen: '
                                                                                                                   '1 '
                                                                                                                   'Bitcoin '
                                                                                                                   '= '
                                                                                                                   '100.000.000 '
                                                                                                                   'Sats.',
 'Swap Shop: The Trading Chain': 'Tauschladen: Die Tauschkette',
 'Swapping things is tricky when nobody wants what you have. Money makes trading easy.': 'Tauschen ist schwierig, wenn '
                                                                                         'niemand haben will, was du '
                                                                                         'hast. Geld macht Handeln '
                                                                                         'einfach.',
 'Now or Later?': 'Jetzt oder später?',
 'Patience and saving goals: sometimes waiting gets you something bigger.': 'Geduld und Sparziele: Manchmal bekommt '
                                                                            'man durch Warten etwas Größeres.',
 'What Makes Good Money?': 'Was ist gutes Geld?',
 'Only 21 Million': 'Nur 21 Millionen',
 'What makes something work well as money, and scarcity: there will only ever be 21 million bitcoin.': 'Was etwas zu '
                                                                                                       'gutem Geld '
                                                                                                       'macht, und '
                                                                                                       'Knappheit: Es '
                                                                                                       'wird immer nur '
                                                                                                       '21 Millionen '
                                                                                                       'Bitcoin geben.',
 "Piggy's Secret Seal": 'Piggys geheimes Siegel',
 'Codes hide messages, and good keys come from real randomness. A digital signature, made with a private key that is never shared, proves who sent a message.': 'Codes '
                                                                                                                                                                'verstecken '
                                                                                                                                                                'Nachrichten, '
                                                                                                                                                                'gute '
                                                                                                                                                                'Schlüssel '
                                                                                                                                                                'brauchen '
                                                                                                                                                                'echten '
                                                                                                                                                                'Zufall. '
                                                                                                                                                                'Eine '
                                                                                                                                                                'Signatur '
                                                                                                                                                                'mit '
                                                                                                                                                                'dem '
                                                                                                                                                                'nie '
                                                                                                                                                                'geteilten '
                                                                                                                                                                'privaten '
                                                                                                                                                                'Schlüssel '
                                                                                                                                                                'beweist, '
                                                                                                                                                                'wer '
                                                                                                                                                                'etwas '
                                                                                                                                                                'geschickt '
                                                                                                                                                                'hat.',
 'Spot the Scam!': 'Erkenne den Betrug!',
 'Online safety: use a nym, keep personal details private, never share seed words or keys.': 'Sicher im Netz: einen '
                                                                                             'Nym benutzen, '
                                                                                             'Persönliches für sich '
                                                                                             'behalten, nie '
                                                                                             'Seed-Wörter oder '
                                                                                             'Schlüssel weitergeben.',
 'Who Finds the Block?': 'Wer findet den Block?',
 'Build a Block': 'Bau einen Block',
 'How the network agrees and stays safe: a new block about every 10 minutes, miners, fees and the halving.': 'Wie das '
                                                                                                             'Netzwerk '
                                                                                                             'sich '
                                                                                                             'einigt '
                                                                                                             'und '
                                                                                                             'sicher '
                                                                                                             'bleibt: '
                                                                                                             'Miner, '
                                                                                                             'Gebühren, '
                                                                                                             'Halbierung, '
                                                                                                             'etwa '
                                                                                                             'alle 10 '
                                                                                                             'Minuten '
                                                                                                             'ein '
                                                                                                             'Block.',
 'Smart Saver certificate': 'Kluger-Sparer-Urkunde',
 'Creativity, a quiz to look back on what they learnt, a real saving goal to track at home, and a certificate to celebrate.': 'Kreativität, '
                                                                                                                              'ein '
                                                                                                                              'Quiz '
                                                                                                                              'zum '
                                                                                                                              'Wiederholen, '
                                                                                                                              'ein '
                                                                                                                              'echtes '
                                                                                                                              'Sparziel '
                                                                                                                              'für '
                                                                                                                              'zu '
                                                                                                                              'Hause '
                                                                                                                              'und '
                                                                                                                              'eine '
                                                                                                                              'Urkunde '
                                                                                                                              'zum '
                                                                                                                              'Feiern.',
 'Print single pages: every activity works on its own.': 'Einzelne Seiten drucken: Jede Aufgabe steht für sich.',
 'The dice race (Who Finds the Block?) works best in groups of 3-4. Every miner needs two dice.': 'Das Würfelrennen '
                                                                                                  '(Wer findet den '
                                                                                                  'Block?) klappt gut '
                                                                                                  'in Gruppen zu 3-4. '
                                                                                                  'Jeder Miner braucht '
                                                                                                  'zwei Würfel.',
 'The TALK ABOUT IT AT HOME boxes make good homework conversation starters.': 'Die Kästen SPRICH ZU HAUSE DARÜBER sind '
                                                                              'gute Gesprächsanlässe als Hausaufgabe.',
 'The answers are at the back of the book.': 'Die Lösungen stehen hinten im Buch.',
 'Using it in class': 'Im Unterricht',
 'A note on safety': 'Zur Sicherheit',
 'We never ask children to buy, hold or send real bitcoin. Every activity uses play money and pretend keys only. A real wallet is only for later, set up together with a trusted grown-up.': 'Kinder '
                                                                                                                                                                                             'sollen '
                                                                                                                                                                                             'nie '
                                                                                                                                                                                             'echte '
                                                                                                                                                                                             'Bitcoin '
                                                                                                                                                                                             'kaufen, '
                                                                                                                                                                                             'aufbewahren '
                                                                                                                                                                                             'oder '
                                                                                                                                                                                             'senden. '
                                                                                                                                                                                             'Geübt '
                                                                                                                                                                                             'wird '
                                                                                                                                                                                             'nur '
                                                                                                                                                                                             'mit '
                                                                                                                                                                                             'Spielgeld '
                                                                                                                                                                                             'und '
                                                                                                                                                                                             'ausgedachten '
                                                                                                                                                                                             'Schlüsseln. '
                                                                                                                                                                                             'Eine '
                                                                                                                                                                                             'echte '
                                                                                                                                                                                             'Wallet '
                                                                                                                                                                                             'gibt '
                                                                                                                                                                                             'es '
                                                                                                                                                                                             'erst '
                                                                                                                                                                                             'später, '
                                                                                                                                                                                             'zusammen '
                                                                                                                                                                                             'mit '
                                                                                                                                                                                             'einem '
                                                                                                                                                                                             'Erwachsenen, '
                                                                                                                                                                                             'dem '
                                                                                                                                                                                             'man '
                                                                                                                                                                                             'vertraut.',
 'Lightning Piggy has a bag of acorns, but he really wants a kite! At the Swap Shop there is no money. A hero will only swap if they WANT what Piggy HAS.': 'Lightning '
                                                                                                                                                            'Piggy '
                                                                                                                                                            'hat '
                                                                                                                                                            'Eicheln, '
                                                                                                                                                            'aber '
                                                                                                                                                            'er '
                                                                                                                                                            'möchte '
                                                                                                                                                            'einen '
                                                                                                                                                            'Drachen! '
                                                                                                                                                            'Im '
                                                                                                                                                            'Tauschladen '
                                                                                                                                                            'gibt '
                                                                                                                                                            'es '
                                                                                                                                                            'kein '
                                                                                                                                                            'Geld. '
                                                                                                                                                            'Ein '
                                                                                                                                                            'Held '
                                                                                                                                                            'tauscht '
                                                                                                                                                            'nur, '
                                                                                                                                                            'wenn '
                                                                                                                                                            'er '
                                                                                                                                                            'MÖCHTE, '
                                                                                                                                                            'was '
                                                                                                                                                            'Piggy '
                                                                                                                                                            'HAT.',
 '1. Meet the market': '1. Der Markt',
 '2. Find the trading chain': '2. Finde die Tauschkette',
 '3. Now the market uses sats!': '3. Jetzt gibt es Sats auf dem Markt!',
 'Write who Piggy swaps with, in order, and what he gets each time. Clever trick: start at the kite and work backwards! Who has the kite? What do they want?': 'Schreib '
                                                                                                                                                               'der '
                                                                                                                                                               'Reihe '
                                                                                                                                                               'nach '
                                                                                                                                                               'auf, '
                                                                                                                                                               'mit '
                                                                                                                                                               'wem '
                                                                                                                                                               'Piggy '
                                                                                                                                                               'tauscht '
                                                                                                                                                               'und '
                                                                                                                                                               'was '
                                                                                                                                                               'er '
                                                                                                                                                               'jedes '
                                                                                                                                                               'Mal '
                                                                                                                                                               'bekommt. '
                                                                                                                                                               'Schlauer '
                                                                                                                                                               'Trick: '
                                                                                                                                                               'Fang '
                                                                                                                                                               'beim '
                                                                                                                                                               'Drachen '
                                                                                                                                                               'an '
                                                                                                                                                               'und '
                                                                                                                                                               'geh '
                                                                                                                                                               'rückwärts! '
                                                                                                                                                               'Wer '
                                                                                                                                                               'hat '
                                                                                                                                                               'den '
                                                                                                                                                               'Drachen? '
                                                                                                                                                               'Was '
                                                                                                                                                               'möchte '
                                                                                                                                                               'er '
                                                                                                                                                               'haben?',
 'Swap with:': 'Tausch mit:',
 'Piggy gets:': 'Piggy bekommt:',
 'How many swaps did Piggy need?': 'Wie oft musste Piggy tauschen?',
 'Everyone in the market now buys and sells for sats. Lightning Piggy has 50 sats in his piggy bank, and Schifty sells the kite for 30 sats.': 'Jetzt '
                                                                                                                                               'kaufen '
                                                                                                                                               'und '
                                                                                                                                               'verkaufen '
                                                                                                                                               'alle '
                                                                                                                                               'auf '
                                                                                                                                               'dem '
                                                                                                                                               'Markt '
                                                                                                                                               'mit '
                                                                                                                                               'Sats. '
                                                                                                                                               'Lightning '
                                                                                                                                               'Piggy '
                                                                                                                                               'hat '
                                                                                                                                               '50 '
                                                                                                                                               'Sats '
                                                                                                                                               'in '
                                                                                                                                               'seinem '
                                                                                                                                               'Sparschwein, '
                                                                                                                                               'und '
                                                                                                                                               'Schifty '
                                                                                                                                               'verkauft '
                                                                                                                                               'den '
                                                                                                                                               'Drachen '
                                                                                                                                               'für '
                                                                                                                                               '30 '
                                                                                                                                               'Sats.',
 'a) How many trades does Piggy need now to get the kite?': 'a) Wie viele Schritte braucht Piggy jetzt, um den Drachen '
                                                            'zu bekommen?',
 'b) Piggy buys the kite. How many sats does he have left?': 'b) Piggy kauft den Drachen. Wie viele Sats hat er noch?',
 "c) Then Lightning Squirrel buys Piggy's acorns for 15 sats. How many sats does Piggy have now?": 'c) Dann kauft '
                                                                                                   'Lightning Squirrel '
                                                                                                   'Piggys Eicheln für '
                                                                                                   '15 Sats. Wie viele '
                                                                                                   'Sats hat Piggy '
                                                                                                   'jetzt?',
 'Swapping only works when BOTH of you want what the other one has, and that is rare! Sats are something everyone accepts, so one step is enough.': 'Tauschen '
                                                                                                                                                    'klappt '
                                                                                                                                                    'nur, '
                                                                                                                                                    'wenn '
                                                                                                                                                    'JEDER '
                                                                                                                                                    'von '
                                                                                                                                                    'euch '
                                                                                                                                                    'das '
                                                                                                                                                    'will, '
                                                                                                                                                    'was '
                                                                                                                                                    'der '
                                                                                                                                                    'andere '
                                                                                                                                                    'hat '
                                                                                                                                                    '– '
                                                                                                                                                    'und '
                                                                                                                                                    'das '
                                                                                                                                                    'ist '
                                                                                                                                                    'selten! '
                                                                                                                                                    'Sats '
                                                                                                                                                    'nimmt '
                                                                                                                                                    'jeder '
                                                                                                                                                    'an, '
                                                                                                                                                    'deshalb '
                                                                                                                                                    'reicht '
                                                                                                                                                    'ein '
                                                                                                                                                    'einziger '
                                                                                                                                                    'Schritt.',
 'If there was no money, what could your family swap to get a loaf of bread?': 'Wenn es kein Geld gäbe: Was könnte '
                                                                               'deine Familie für ein Brot tauschen?',
 'has': 'hat',
 'wants': 'möchte',
 'acorns': 'Eicheln',
 'kite': 'Drachen',
 'carrot': 'Karotte',
 'ball': 'Ball',
 'banana': 'Banane',
 'fish': 'Fisch',
 'moon rock': 'Mondstein',
 "2) {chain}. That is {n} swaps. Lightning Penguin is a dead end: her fish only gets Hodlnaut's moon rock, and nobody wants a moon rock.  3) a) Just 1 trade: Piggy pays with sats.  b) {s} - {p} = {l} sats  c) {l} + {q} = {t} sats": '2) '
                                                                                                                                                                                                                                        '{chain}. '
                                                                                                                                                                                                                                        'Das '
                                                                                                                                                                                                                                        'sind '
                                                                                                                                                                                                                                        '{n} '
                                                                                                                                                                                                                                        'Tauschgeschäfte. '
                                                                                                                                                                                                                                        'Lightning '
                                                                                                                                                                                                                                        'Penguin '
                                                                                                                                                                                                                                        'ist '
                                                                                                                                                                                                                                        'eine '
                                                                                                                                                                                                                                        'Sackgasse: '
                                                                                                                                                                                                                                        'Für '
                                                                                                                                                                                                                                        'ihren '
                                                                                                                                                                                                                                        'Fisch '
                                                                                                                                                                                                                                        'gibt '
                                                                                                                                                                                                                                        'es '
                                                                                                                                                                                                                                        'nur '
                                                                                                                                                                                                                                        'Hodlnauts '
                                                                                                                                                                                                                                        'Mondstein, '
                                                                                                                                                                                                                                        'und '
                                                                                                                                                                                                                                        'den '
                                                                                                                                                                                                                                        'möchte '
                                                                                                                                                                                                                                        'niemand.  '
                                                                                                                                                                                                                                        '3) '
                                                                                                                                                                                                                                        'a) '
                                                                                                                                                                                                                                        'Nur '
                                                                                                                                                                                                                                        '1 '
                                                                                                                                                                                                                                        'Schritt: '
                                                                                                                                                                                                                                        'Piggy '
                                                                                                                                                                                                                                        'bezahlt '
                                                                                                                                                                                                                                        'mit '
                                                                                                                                                                                                                                        'Sats.  '
                                                                                                                                                                                                                                        'b) '
                                                                                                                                                                                                                                        '{s} '
                                                                                                                                                                                                                                        '- '
                                                                                                                                                                                                                                        '{p} '
                                                                                                                                                                                                                                        '= '
                                                                                                                                                                                                                                        '{l} '
                                                                                                                                                                                                                                        'Sats  '
                                                                                                                                                                                                                                        'c) '
                                                                                                                                                                                                                                        '{l} '
                                                                                                                                                                                                                                        '+ '
                                                                                                                                                                                                                                        '{q} '
                                                                                                                                                                                                                                        '= '
                                                                                                                                                                                                                                        '{t} '
                                                                                                                                                                                                                                        'Sats',
 'Lightning Piggy earned 10 sats for chores. Spend them now, or save them for later?': 'Lightning Piggy hat 10 Sats '
                                                                                       'fürs Helfen verdient. Jetzt '
                                                                                       'ausgeben oder sparen?',
 '1. Two paths': '1. Zwei Wege',
 '10 sats': '10 Sats',
 'Path A: Spend now': 'Weg A: Jetzt ausgeben',
 'He buys a sweet for 10 sats. Yum!': 'Er kauft ein Bonbon für 10 Sats. Lecker!',
 'Sats left:': 'Übrige Sats:',
 'Path B: Save for later': 'Weg B: Für später sparen',
 'He saves 10 sats every week.': 'Er spart jede Woche 10 Sats.',
 'Week': 'Woche',
 'sats saved': 'Sats gespart',
 'Kite: 40 sats': 'Drachen: 40 Sats',
 'In week': 'In Woche',
 'he can buy it!': 'kann er ihn kaufen!',
 '2. Would you rather...?': '2. Was wäre dir lieber...?',
 'There is no wrong answer! Tick one, then write why.': 'Es gibt keine falsche Antwort! Kreuz eins an und schreib, '
                                                        'warum.',
 '1 sticker today': '1 Sticker heute',
 '3 stickers on Saturday': '3 Sticker am Samstag',
 'Eat 1 sunflower seed now': 'Jetzt 1 Sonnenblumenkern essen',
 'Plant it and grow a sunflower full of seeds': 'Ihn einpflanzen und eine Sonnenblume voller Kerne ernten',
 '1 biscuit now': '1 Keks jetzt',
 'Bake a whole tray of biscuits together later': 'Später zusammen ein ganzes Blech Kekse backen',
 'or': 'oder',
 'Because...': 'Weil...',
 "3. Lightning Squirrel's winter nuts": '3. Lightning Squirrels Nüsse für den Winter',
 'Every autumn, Lightning Squirrel finds lots of nuts. She eats some now, because she is hungry. She hides the rest in a hollow tree. When the snow comes, she has plenty to eat, and some to share!': 'Jeden '
                                                                                                                                                                                                       'Herbst '
                                                                                                                                                                                                       'findet '
                                                                                                                                                                                                       'Lightning '
                                                                                                                                                                                                       'Squirrel '
                                                                                                                                                                                                       'viele '
                                                                                                                                                                                                       'Nüsse. '
                                                                                                                                                                                                       'Ein '
                                                                                                                                                                                                       'paar '
                                                                                                                                                                                                       'isst '
                                                                                                                                                                                                       'sie '
                                                                                                                                                                                                       'gleich, '
                                                                                                                                                                                                       'weil '
                                                                                                                                                                                                       'sie '
                                                                                                                                                                                                       'Hunger '
                                                                                                                                                                                                       'hat. '
                                                                                                                                                                                                       'Den '
                                                                                                                                                                                                       'Rest '
                                                                                                                                                                                                       'versteckt '
                                                                                                                                                                                                       'sie '
                                                                                                                                                                                                       'in '
                                                                                                                                                                                                       'einem '
                                                                                                                                                                                                       'hohlen '
                                                                                                                                                                                                       'Baum. '
                                                                                                                                                                                                       'Wenn '
                                                                                                                                                                                                       'der '
                                                                                                                                                                                                       'Schnee '
                                                                                                                                                                                                       'kommt, '
                                                                                                                                                                                                       'hat '
                                                                                                                                                                                                       'sie '
                                                                                                                                                                                                       'genug '
                                                                                                                                                                                                       'zu '
                                                                                                                                                                                                       'essen '
                                                                                                                                                                                                       'und '
                                                                                                                                                                                                       'noch '
                                                                                                                                                                                                       'etwas '
                                                                                                                                                                                                       'zum '
                                                                                                                                                                                                       'Teilen!',
 'She hides 5 nuts a day for 6 days. How many nuts are in her tree?': 'Sie versteckt 6 Tage lang jeden Tag 5 Nüsse. '
                                                                      'Wie viele Nüsse sind in ihrem Baum?',
 '4. My savings goal': '4. Mein Sparziel',
 'Row c) is your own goal!': 'Zeile c) ist dein eigenes Ziel!',
 'If I save': 'Wenn ich jede Woche',
 'sats a week, I reach': 'Sats spare, erreiche ich',
 'sats in': 'Sats in',
 'weeks.': 'Wochen.',
 'Patience is a superpower! But spending on things you need or love is fine too.': 'Geduld ist eine Superkraft! Aber '
                                                                                   'für Dinge, die du brauchst oder '
                                                                                   'liebst, darfst du auch Sats '
                                                                                   'ausgeben.',
 'What is something worth waiting for? And what is worth having right now?': 'Worauf lohnt es sich zu warten? Und was '
                                                                             'ist es wert, es gleich zu haben?',
 "1) Path A: {} sats left. Path B: week 2 = {}, week 3 = {}, week 4 = {} sats, so he can buy the kite in week {}. Both paths are fine: it's your choice!  2) Any answer is right if you say why.  3) {} x {} = {} nuts  4) a) {} / {} = {} weeks  b) {} / {} = {} weeks": '1) '
                                                                                                                                                                                                                                                                          'Weg '
                                                                                                                                                                                                                                                                          'A: '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'Sats '
                                                                                                                                                                                                                                                                          'bleiben '
                                                                                                                                                                                                                                                                          'übrig. '
                                                                                                                                                                                                                                                                          'Weg '
                                                                                                                                                                                                                                                                          'B: '
                                                                                                                                                                                                                                                                          'Woche '
                                                                                                                                                                                                                                                                          '2 '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{}, '
                                                                                                                                                                                                                                                                          'Woche '
                                                                                                                                                                                                                                                                          '3 '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{}, '
                                                                                                                                                                                                                                                                          'Woche '
                                                                                                                                                                                                                                                                          '4 '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'Sats, '
                                                                                                                                                                                                                                                                          'also '
                                                                                                                                                                                                                                                                          'kann '
                                                                                                                                                                                                                                                                          'er '
                                                                                                                                                                                                                                                                          'den '
                                                                                                                                                                                                                                                                          'Drachen '
                                                                                                                                                                                                                                                                          'in '
                                                                                                                                                                                                                                                                          'Woche '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'kaufen. '
                                                                                                                                                                                                                                                                          'Beide '
                                                                                                                                                                                                                                                                          'Wege '
                                                                                                                                                                                                                                                                          'sind '
                                                                                                                                                                                                                                                                          'in '
                                                                                                                                                                                                                                                                          'Ordnung: '
                                                                                                                                                                                                                                                                          'Du '
                                                                                                                                                                                                                                                                          'entscheidest!  '
                                                                                                                                                                                                                                                                          '2) '
                                                                                                                                                                                                                                                                          'Jede '
                                                                                                                                                                                                                                                                          'Antwort '
                                                                                                                                                                                                                                                                          'ist '
                                                                                                                                                                                                                                                                          'richtig, '
                                                                                                                                                                                                                                                                          'wenn '
                                                                                                                                                                                                                                                                          'du '
                                                                                                                                                                                                                                                                          'sagst, '
                                                                                                                                                                                                                                                                          'warum.  '
                                                                                                                                                                                                                                                                          '3) '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'x '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'Nüsse  '
                                                                                                                                                                                                                                                                          '4) '
                                                                                                                                                                                                                                                                          'a) '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '/ '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'Wochen  '
                                                                                                                                                                                                                                                                          'b) '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '/ '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'Wochen',
 'Money': 'Geld',
 'The Money Test': 'Der Geld-Test',
 'People have used shells, salt and even giant stones as money. Which things work best? Put a tick (✓) in a box for YES, or a cross (X) for NO.': 'Menschen '
                                                                                                                                                  'haben '
                                                                                                                                                  'schon '
                                                                                                                                                  'Muscheln, '
                                                                                                                                                  'Salz '
                                                                                                                                                  'und '
                                                                                                                                                  'sogar '
                                                                                                                                                  'riesige '
                                                                                                                                                  'Steine '
                                                                                                                                                  'als '
                                                                                                                                                  'Geld '
                                                                                                                                                  'benutzt. '
                                                                                                                                                  'Was '
                                                                                                                                                  'klappt '
                                                                                                                                                  'am '
                                                                                                                                                  'besten? '
                                                                                                                                                  'Mach '
                                                                                                                                                  'einen '
                                                                                                                                                  'Haken '
                                                                                                                                                  '(✓) '
                                                                                                                                                  'für '
                                                                                                                                                  'JA '
                                                                                                                                                  'oder '
                                                                                                                                                  'ein '
                                                                                                                                                  'Kreuz '
                                                                                                                                                  '(X) '
                                                                                                                                                  'für '
                                                                                                                                                  'NEIN.',
 'Hard to make more': 'Schwer zu vermehren',
 'Lasts a long time': 'Hält sehr lange',
 'Quick to send far away': 'Schnell weit weg zu schicken',
 'Splits into small bits': 'Lässt sich fein teilen',
 'Apples': 'Äpfel',
 'Sand': 'Sand',
 'Seashells': 'Muscheln',
 'Gold': 'Gold',
 'Paper stickers anyone can print': 'Papier-Sticker, die jeder drucken kann',
 'Bitcoin': 'Bitcoin',
 'trees grow more every year, apples go rotten, they are heavy to send, and cut pieces go brown': 'Bäume tragen jedes '
                                                                                                  'Jahr neue, Äpfel '
                                                                                                  'verfaulen, sie sind '
                                                                                                  'schwer zu '
                                                                                                  'verschicken, und '
                                                                                                  'Apfelstücke werden '
                                                                                                  'braun',
 'it lasts and splits into tiny grains, but beaches are full of it, so anyone can get more': 'Sand hält und lässt sich '
                                                                                             'in winzige Körner '
                                                                                             'teilen, aber Strände '
                                                                                             'sind voll davon, also '
                                                                                             'kann jeder mehr holen',
 'they last, but the sea keeps washing up more, and a broken shell is just broken': 'sie halten, aber das Meer spült '
                                                                                    'immer neue an, und eine '
                                                                                    'zerbrochene Muschel ist einfach '
                                                                                    'kaputt',
 'hard to dig up and it never rusts, but it is heavy to send far and hard to cut into exact tiny bits': 'schwer '
                                                                                                        'auszugraben '
                                                                                                        'und rostet '
                                                                                                        'nie, aber es '
                                                                                                        'ist mühsam, '
                                                                                                        'Gold weit zu '
                                                                                                        'verschicken, '
                                                                                                        'und schwer, '
                                                                                                        'es in genaue '
                                                                                                        'winzige '
                                                                                                        'Stücke zu '
                                                                                                        'teilen',
 'anyone can print more, paper tears and fades, and a cut sticker is just a ruined sticker': 'jeder kann mehr drucken, '
                                                                                             'Papier reißt und '
                                                                                             'verblasst, und ein '
                                                                                             'zerschnittener Sticker '
                                                                                             'ist einfach kaputt',
 'only 21 million ever, kept on thousands of computers, sent around the world in minutes, and splits into 100,000,000 sats': 'nur '
                                                                                                                             '21 '
                                                                                                                             'Millionen, '
                                                                                                                             'für '
                                                                                                                             'immer, '
                                                                                                                             'gespeichert '
                                                                                                                             'auf '
                                                                                                                             'Tausenden '
                                                                                                                             'Computern, '
                                                                                                                             'in '
                                                                                                                             'Minuten '
                                                                                                                             'um '
                                                                                                                             'die '
                                                                                                                             'ganze '
                                                                                                                             'Welt '
                                                                                                                             'geschickt, '
                                                                                                                             'und '
                                                                                                                             'teilbar '
                                                                                                                             'in '
                                                                                                                             '100.000.000 '
                                                                                                                             'Sats',
 '19,500,000': '19.500.000',
 'a) 21,000,000 x 100,000,000 = 2,100,000,000,000,000 sats  b) 21,000,000 - 19,500,000 = 1,500,000 bitcoin  c) 1,500,000 x 100,000,000 = 150,000,000,000,000 sats': 'a) '
                                                                                                                                                                    '21.000.000 '
                                                                                                                                                                    'x '
                                                                                                                                                                    '100.000.000 '
                                                                                                                                                                    '= '
                                                                                                                                                                    '2.100.000.000.000.000 '
                                                                                                                                                                    'Sats  '
                                                                                                                                                                    'b) '
                                                                                                                                                                    '21.000.000 '
                                                                                                                                                                    '- '
                                                                                                                                                                    '19.500.000 '
                                                                                                                                                                    '= '
                                                                                                                                                                    '1.500.000 '
                                                                                                                                                                    'Bitcoin  '
                                                                                                                                                                    'c) '
                                                                                                                                                                    '1.500.000 '
                                                                                                                                                                    'x '
                                                                                                                                                                    '100.000.000 '
                                                                                                                                                                    '= '
                                                                                                                                                                    '150.000.000.000.000 '
                                                                                                                                                                    'Sats',
 "Lightning Lion's class earns golden stickers for being kind. Everyone loves them, because they are hard to get. Then Craig the trickster rat finds the sticker printer and prints 10,000 more!": 'Die '
                                                                                                                                                                                                   'Klasse '
                                                                                                                                                                                                   'von '
                                                                                                                                                                                                   'Lightning '
                                                                                                                                                                                                   'Lion '
                                                                                                                                                                                                   'bekommt '
                                                                                                                                                                                                   'goldene '
                                                                                                                                                                                                   'Sticker '
                                                                                                                                                                                                   'fürs '
                                                                                                                                                                                                   'Nettsein. '
                                                                                                                                                                                                   'Alle '
                                                                                                                                                                                                   'lieben '
                                                                                                                                                                                                   'sie, '
                                                                                                                                                                                                   'weil '
                                                                                                                                                                                                   'sie '
                                                                                                                                                                                                   'selten '
                                                                                                                                                                                                   'sind. '
                                                                                                                                                                                                   'Dann '
                                                                                                                                                                                                   'findet '
                                                                                                                                                                                                   'Craig, '
                                                                                                                                                                                                   'die '
                                                                                                                                                                                                   'Schwindler-Ratte, '
                                                                                                                                                                                                   'den '
                                                                                                                                                                                                   'Sticker-Drucker '
                                                                                                                                                                                                   'und '
                                                                                                                                                                                                   'druckt '
                                                                                                                                                                                                   '10.000 '
                                                                                                                                                                                                   'Stück '
                                                                                                                                                                                                   'mehr!',
 'If anyone could print more golden stickers, would they still be special? Why?': 'Wenn jeder mehr goldene Sticker '
                                                                                  'drucken könnte, wären sie dann noch '
                                                                                  'etwas Besonderes? Warum?',
 'Bitcoin is different: there will only ever be 21 million bitcoin, and nobody can print more, not even Satoshi! Thousands of computers all over the world check the rules.': 'Bitcoin '
                                                                                                                                                                              'ist '
                                                                                                                                                                              'anders: '
                                                                                                                                                                              'Es '
                                                                                                                                                                              'wird '
                                                                                                                                                                              'nie '
                                                                                                                                                                              'mehr '
                                                                                                                                                                              'als '
                                                                                                                                                                              '21 '
                                                                                                                                                                              'Millionen '
                                                                                                                                                                              'Bitcoin '
                                                                                                                                                                              'geben, '
                                                                                                                                                                              'und '
                                                                                                                                                                              'niemand '
                                                                                                                                                                              'kann '
                                                                                                                                                                              'mehr '
                                                                                                                                                                              'drucken, '
                                                                                                                                                                              'nicht '
                                                                                                                                                                              'einmal '
                                                                                                                                                                              'Satoshi! '
                                                                                                                                                                              'Tausende '
                                                                                                                                                                              'Computer '
                                                                                                                                                                              'auf '
                                                                                                                                                                              'der '
                                                                                                                                                                              'ganzen '
                                                                                                                                                                              'Welt '
                                                                                                                                                                              'prüfen '
                                                                                                                                                                              'die '
                                                                                                                                                                              'Regeln.',
 'a) 1 bitcoin = 100,000,000 sats. How many sats will there ever be? (21,000,000 x 100,000,000)': 'a) 1 Bitcoin = '
                                                                                                  '100.000.000 Sats. '
                                                                                                  'Wie viele Sats wird '
                                                                                                  'es insgesamt geben? '
                                                                                                  '(21.000.000 x '
                                                                                                  '100.000.000)',
 'b) Imagine {} bitcoin have been found so far. How many are still left to find?': 'b) Stell dir vor, bisher wurden {} '
                                                                                   'Bitcoin gefunden. Wie viele sind '
                                                                                   'noch zu finden?',
 'c) How many sats are in the bitcoin still left to find?': 'c) Wie viele Sats stecken in den Bitcoin, die noch zu '
                                                            'finden sind?',
 'If you were stuck on a desert island, what would you use as money? Which boxes of the Money Test would it tick?': 'Stell '
                                                                                                                    'dir '
                                                                                                                    'vor, '
                                                                                                                    'du '
                                                                                                                    'sitzt '
                                                                                                                    'auf '
                                                                                                                    'einer '
                                                                                                                    'einsamen '
                                                                                                                    'Insel '
                                                                                                                    'fest: '
                                                                                                                    'Was '
                                                                                                                    'würdest '
                                                                                                                    'du '
                                                                                                                    'als '
                                                                                                                    'Geld '
                                                                                                                    'benutzen? '
                                                                                                                    'Bei '
                                                                                                                    'welchen '
                                                                                                                    'Kästchen '
                                                                                                                    'im '
                                                                                                                    'Geld-Test '
                                                                                                                    'bekäme '
                                                                                                                    'es '
                                                                                                                    'einen '
                                                                                                                    'Haken?',
 '1) The boxes in order: hard to make more / lasts a long time / quick to send far / splits into small bits. ': '1) '
                                                                                                                'Die '
                                                                                                                'Kästchen '
                                                                                                                'der '
                                                                                                                'Reihe '
                                                                                                                'nach: '
                                                                                                                'schwer '
                                                                                                                'zu '
                                                                                                                'vermehren '
                                                                                                                '/ '
                                                                                                                'hält '
                                                                                                                'sehr '
                                                                                                                'lange '
                                                                                                                '/ '
                                                                                                                'schnell '
                                                                                                                'weit '
                                                                                                                'weg '
                                                                                                                'zu '
                                                                                                                'schicken '
                                                                                                                '/ '
                                                                                                                'lässt '
                                                                                                                'sich '
                                                                                                                'fein '
                                                                                                                'teilen. ',
 'Some boxes are tricky: if you can explain a different answer, that counts too. The reasons matter most!': 'Manche '
                                                                                                            'Kästchen '
                                                                                                            'sind '
                                                                                                            'knifflig: '
                                                                                                            'Wenn du '
                                                                                                            'eine '
                                                                                                            'andere '
                                                                                                            'Antwort '
                                                                                                            'erklären '
                                                                                                            'kannst, '
                                                                                                            'zählt sie '
                                                                                                            'auch. Die '
                                                                                                            'Gründe '
                                                                                                            'sind das '
                                                                                                            'Wichtigste!',
 '  2) Any honest answer is good! If anyone can print more, they stop being special.  ': '  2) Jede ehrliche Antwort '
                                                                                         'ist gut! Wenn jeder mehr '
                                                                                         'drucken kann, sind sie '
                                                                                         'nichts Besonderes mehr.  ',
 'Digital signatures': 'Digitale Signaturen',
 'Lightning Piggy closes his letters with a seal. But tricksters copy seals! Learn how a seal works, then find out which letters Piggy really sent.': 'Lightning '
                                                                                                                                                      'Piggy '
                                                                                                                                                      'verschließt '
                                                                                                                                                      'seine '
                                                                                                                                                      'Briefe '
                                                                                                                                                      'mit '
                                                                                                                                                      'einem '
                                                                                                                                                      'Siegel. '
                                                                                                                                                      'Aber '
                                                                                                                                                      'Schwindler '
                                                                                                                                                      'fälschen '
                                                                                                                                                      'Siegel! '
                                                                                                                                                      'Lern, '
                                                                                                                                                      'wie '
                                                                                                                                                      'ein '
                                                                                                                                                      'Siegel '
                                                                                                                                                      'funktioniert, '
                                                                                                                                                      'und '
                                                                                                                                                      'finde '
                                                                                                                                                      'dann '
                                                                                                                                                      'heraus, '
                                                                                                                                                      'welche '
                                                                                                                                                      'Briefe '
                                                                                                                                                      'wirklich '
                                                                                                                                                      'von '
                                                                                                                                                      'Piggy '
                                                                                                                                                      'sind.',
 'Piggy has a secret stamp. He never shows it and never shares it. It is like a private key.': 'Piggy hat einen '
                                                                                               'geheimen Stempel. Er '
                                                                                               'zeigt ihn nie und gibt '
                                                                                               'ihn nie her. Er ist '
                                                                                               'wie ein privater '
                                                                                               'Schlüssel.',
 'Everyone has seen what his seal print looks like. It is like a public key, so anyone can check a letter.': 'Alle '
                                                                                                             'wissen, '
                                                                                                             'wie sein '
                                                                                                             'Siegelabdruck '
                                                                                                             'aussieht. '
                                                                                                             'Er ist '
                                                                                                             'wie ein '
                                                                                                             'öffentlicher '
                                                                                                             'Schlüssel: '
                                                                                                             'So kann '
                                                                                                             'jeder '
                                                                                                             'einen '
                                                                                                             'Brief '
                                                                                                             'prüfen.',
 "Bitcoin's seals are even cleverer than wax: each seal fits only its own message. If anyone changes even one word after sealing, the check fails!": 'Die '
                                                                                                                                                     'Siegel '
                                                                                                                                                     'von '
                                                                                                                                                     'Bitcoin '
                                                                                                                                                     'sind '
                                                                                                                                                     'noch '
                                                                                                                                                     'schlauer '
                                                                                                                                                     'als '
                                                                                                                                                     'Wachs: '
                                                                                                                                                     'Jedes '
                                                                                                                                                     'Siegel '
                                                                                                                                                     'passt '
                                                                                                                                                     'nur '
                                                                                                                                                     'zu '
                                                                                                                                                     'seiner '
                                                                                                                                                     'eigenen '
                                                                                                                                                     'Nachricht. '
                                                                                                                                                     'Ändert '
                                                                                                                                                     'jemand '
                                                                                                                                                     'nach '
                                                                                                                                                     'dem '
                                                                                                                                                     'Siegeln '
                                                                                                                                                     'auch '
                                                                                                                                                     'nur '
                                                                                                                                                     'ein '
                                                                                                                                                     'Wort, '
                                                                                                                                                     'geht '
                                                                                                                                                     'die '
                                                                                                                                                     'Prüfung '
                                                                                                                                                     'schief!',
 "Piggy's public seal print": 'Piggys öffentlicher Abdruck',
 'Real or fake? Check each seal print!': 'Echt oder gefälscht? Prüf jedes Siegel!',
 "Compare each seal with Piggy's public seal print. Tick Real or Fake, and write why.": 'Vergleich jedes Siegel mit '
                                                                                        'Piggys öffentlichem Abdruck. '
                                                                                        'Kreuz Echt oder Gefälscht an '
                                                                                        'und schreib, warum.',
 'Real': 'Echt',
 'Fake': 'Gefälscht',
 'Why?': 'Warum?',
 'Dear Hodlnaut, thank you for the lightning headlight! It helps me find my way.': 'Hallo Hodlnaut, danke für die '
                                                                                   'Blitz-Stirnlampe! Mit ihr finde '
                                                                                   'ich meinen Weg.',
 'Dear Schifty, OK, you can have my headlight. I will take your lump of rock.': 'Hallo Schifty, okay, du kriegst meine '
                                                                                'Stirnlampe. Ich nehme deinen '
                                                                                'Steinklumpen.',
 'Dear Craig, I would love to visit the nest of killer ants. See you there!': 'Hallo Craig, ich würde so gern das Nest '
                                                                              'der Killerameisen besuchen. Bis bald '
                                                                              'dort!',
 'Dear White Rabbit, thank you for the map! It led me to the Chamber of Answers.': 'Hallo Weißes Kaninchen, vielen '
                                                                                   'Dank für die Karte zur Kammer der '
                                                                                   'Antworten!',
 'Dear Torogoz, please send [10|1,000] sats to Craig for helping me.': 'Hallo Torogoz, bitte schick Craig [10|1.000] '
                                                                       'Sats, weil er mir geholfen hat.',
 'Dear Hal, please tell me your secret key, so I can keep it safe for you.': 'Hallo Hal, sag mir bitte deinen geheimen '
                                                                             'Schlüssel. Ich passe gut auf ihn auf.',
 "Secret codes hide a message. A seal proves who sent it. Bitcoin uses seals (digital signatures): payments are not hidden, but only the owner of the secret key can sign them, and everyone can check. That's why you never share your secret key or seed words.": 'Geheimcodes '
                                                                                                                                                                                                                                                                    'verstecken '
                                                                                                                                                                                                                                                                    'eine '
                                                                                                                                                                                                                                                                    'Nachricht. '
                                                                                                                                                                                                                                                                    'Ein '
                                                                                                                                                                                                                                                                    'Siegel '
                                                                                                                                                                                                                                                                    'beweist, '
                                                                                                                                                                                                                                                                    'wer '
                                                                                                                                                                                                                                                                    'sie '
                                                                                                                                                                                                                                                                    'geschickt '
                                                                                                                                                                                                                                                                    'hat. '
                                                                                                                                                                                                                                                                    'Bitcoin '
                                                                                                                                                                                                                                                                    'nutzt '
                                                                                                                                                                                                                                                                    'Siegel '
                                                                                                                                                                                                                                                                    '(digitale '
                                                                                                                                                                                                                                                                    'Signaturen): '
                                                                                                                                                                                                                                                                    'Zahlungen '
                                                                                                                                                                                                                                                                    'sind '
                                                                                                                                                                                                                                                                    'nicht '
                                                                                                                                                                                                                                                                    'versteckt, '
                                                                                                                                                                                                                                                                    'aber '
                                                                                                                                                                                                                                                                    'nur '
                                                                                                                                                                                                                                                                    'wer '
                                                                                                                                                                                                                                                                    'den '
                                                                                                                                                                                                                                                                    'geheimen '
                                                                                                                                                                                                                                                                    'Schlüssel '
                                                                                                                                                                                                                                                                    'hat, '
                                                                                                                                                                                                                                                                    'kann '
                                                                                                                                                                                                                                                                    'sie '
                                                                                                                                                                                                                                                                    'unterschreiben, '
                                                                                                                                                                                                                                                                    'und '
                                                                                                                                                                                                                                                                    'jeder '
                                                                                                                                                                                                                                                                    'kann '
                                                                                                                                                                                                                                                                    'sie '
                                                                                                                                                                                                                                                                    'prüfen. '
                                                                                                                                                                                                                                                                    'Darum '
                                                                                                                                                                                                                                                                    'verrätst '
                                                                                                                                                                                                                                                                    'du '
                                                                                                                                                                                                                                                                    'deinen '
                                                                                                                                                                                                                                                                    'geheimen '
                                                                                                                                                                                                                                                                    'Schlüssel '
                                                                                                                                                                                                                                                                    'und '
                                                                                                                                                                                                                                                                    'deine '
                                                                                                                                                                                                                                                                    'Seed-Phrase '
                                                                                                                                                                                                                                                                    'niemals.',
 'Design your own seal!': 'Entwirf dein eigenes Siegel!',
 'Draw a picture in the middle and a secret pattern of dots around it.': 'Mal ein Bild in die Mitte und ein geheimes '
                                                                         'Punktemuster rundherum.',
 'Where have you seen a signature or a stamp used to show who sent something? Could someone copy it?': 'Wo hast du '
                                                                                                       'schon eine '
                                                                                                       'Unterschrift '
                                                                                                       'oder einen '
                                                                                                       'Stempel '
                                                                                                       'gesehen, der '
                                                                                                       'zeigt, wer '
                                                                                                       'etwas '
                                                                                                       'geschickt hat? '
                                                                                                       'Könnte jemand '
                                                                                                       'ihn '
                                                                                                       'nachmachen?',
 '{}) Real.': '{}) Echt.',
 '{}) Fake: ': '{}) Gefälscht: ',
 'a dot is missing': 'Ein Punkt fehlt',
 'there is an extra dot': 'Da ist ein Punkt zu viel',
 'the bolt is the wrong way round': 'Der Blitz ist falsch herum',
 'the seal print looks right, but "{}" was changed to "{}" after sealing, so the seal no longer fits.': 'Der Abdruck '
                                                                                                        'sieht richtig '
                                                                                                        'aus, aber '
                                                                                                        '„{}“ wurde '
                                                                                                        'nach dem '
                                                                                                        'Siegeln in '
                                                                                                        '„{}“ '
                                                                                                        'geändert. '
                                                                                                        'Darum passt '
                                                                                                        'das Siegel '
                                                                                                        'nicht mehr.',
 "Only Piggy's secret stamp can make his seal, and a Bitcoin seal fits only the exact message that was sealed.": 'Nur '
                                                                                                                 'Piggys '
                                                                                                                 'geheimer '
                                                                                                                 'Stempel '
                                                                                                                 'kann '
                                                                                                                 'sein '
                                                                                                                 'Siegel '
                                                                                                                 'machen, '
                                                                                                                 'und '
                                                                                                                 'ein '
                                                                                                                 'Bitcoin-Siegel '
                                                                                                                 'passt '
                                                                                                                 'nur '
                                                                                                                 'zu '
                                                                                                                 'genau '
                                                                                                                 'der '
                                                                                                                 'Nachricht, '
                                                                                                                 'die '
                                                                                                                 'gesiegelt '
                                                                                                                 'wurde.',
 'Staying safe': 'Sicher bleiben',
 'Never share your seed words or private key!': 'Seed-Phrase und privaten Schlüssel nie verraten!',
 "Too good to be true? It's a trick!": 'Zu schön, um wahr zu sein? Das ist ein Trick!',
 "Hurry, hurry? Slow down, it's a trick!": 'Schnell, schnell? Mach langsam, das ist ein Trick!',
 'No photos, address or school for strangers!': 'Keine Fotos, Adresse oder Schule für Fremde!',
 "Not sure? Don't click, ask a grown-up!": 'Unsicher? Nicht klicken, frag einen Erwachsenen!',
 'HURRY! Your piggy is LOCKED! Pay 500 sats in 5 minutes or lose ALL your sats!': 'SCHNELL! Dein Schweinchen ist '
                                                                                  'GESPERRT! Zahl 500 Sats in 5 '
                                                                                  'Minuten, sonst sind ALLE Sats weg!',
 'Mum': 'Mama',
 'Well done for tidying your room! I sent you 100 sats, just like we agreed.': 'Super, dass du dein Zimmer aufgeräumt '
                                                                               'hast! Ich habe dir 100 Sats geschickt, '
                                                                               'wie abgemacht.',
 'Lightning Piggy help team here! Please type your 12 seed words so we can check your wallet.': 'Hier ist das '
                                                                                                'Piggy-Hilfeteam! Tipp '
                                                                                                'deine 12 Seed-Wörter '
                                                                                                'ein, dann prüfen wir '
                                                                                                'deine Wallet.',
 "someone you don't know": 'jemand, den du nicht kennst',
 'Haha, is this YOU in this video?? Tap here to see: piggy-vid.xyz/w0w': 'Haha, bist DU das in diesem Video?? Tipp '
                                                                         'hier zum Ansehen: piggy-vid.xyz/w0w',
 "your best friend's nym": 'der Nym deines besten Freundes',
 'Good game today! Your rocket was awesome. Shall we play again on Saturday?': 'Tolles Spiel heute! Deine Rakete war '
                                                                               'super. Spielen wir am Samstag wieder?',
 "Send me 1,000 sats and I'll send you 2,000 back! I do it for everyone!": 'Schick mir 1.000 Sats, dann schicke ich '
                                                                           'dir 2.000 zurück! Das mache ich für alle!',
 'Grandpa': 'Opa',
 "See you on Sunday! I'll scan your piggy's QR code and send your birthday sats, like I promised.": 'Bis Sonntag! Wie '
                                                                                                    'versprochen '
                                                                                                    'scanne ich dann '
                                                                                                    'deinen '
                                                                                                    'Piggy-QR-Code für '
                                                                                                    'Geburtstags-Sats.',
 'someone you have never met': 'jemand, den du nie getroffen hast',
 "Hi! I'm new here. Which school do you go to? Send me a photo of you, please!": 'Hi! Ich bin neu hier. Auf welche '
                                                                                 'Schule gehst du? Schick mir bitte '
                                                                                 'ein Foto von dir!',
 'STOP': 'STOPP',
 'THINK': 'DENK NACH',
 'ASK': 'FRAG',
 'Safe': 'Sicher',
 'Scam': 'Betrug',
 'Rule:': 'Regel:',
 '5 Safety Rules': '5 Sicherheitsregeln',
 'Craig the trickster rat hides behind fake nyms. Some messages below are his tricks, and some are from real family and friends. Tick Safe or Scam. For a scam, write the number of the rule it breaks.': 'Die '
                                                                                                                                                                                                          'Schwindler-Ratte '
                                                                                                                                                                                                          'Craig '
                                                                                                                                                                                                          'versteckt '
                                                                                                                                                                                                          'sich '
                                                                                                                                                                                                          'hinter '
                                                                                                                                                                                                          'falschen '
                                                                                                                                                                                                          'Nyms. '
                                                                                                                                                                                                          'Manche '
                                                                                                                                                                                                          'Nachrichten '
                                                                                                                                                                                                          'sind '
                                                                                                                                                                                                          'seine '
                                                                                                                                                                                                          'Tricks, '
                                                                                                                                                                                                          'andere '
                                                                                                                                                                                                          'sind '
                                                                                                                                                                                                          'von '
                                                                                                                                                                                                          'deiner '
                                                                                                                                                                                                          'echten '
                                                                                                                                                                                                          'Familie '
                                                                                                                                                                                                          'und '
                                                                                                                                                                                                          'deinen '
                                                                                                                                                                                                          'Freunden. '
                                                                                                                                                                                                          'Kreuz '
                                                                                                                                                                                                          'Sicher '
                                                                                                                                                                                                          'oder '
                                                                                                                                                                                                          'Betrug '
                                                                                                                                                                                                          'an. '
                                                                                                                                                                                                          'Bei '
                                                                                                                                                                                                          'Betrug: '
                                                                                                                                                                                                          'Schreib '
                                                                                                                                                                                                          'die '
                                                                                                                                                                                                          'Nummer '
                                                                                                                                                                                                          'der '
                                                                                                                                                                                                          'Regel '
                                                                                                                                                                                                          'dazu.',
 'Nobody real ever needs your seed words or private key: not a friend, not a helper, not a game, not a "support team". If a message asks for them, it is always a trick!': 'Kein '
                                                                                                                                                                           'echter '
                                                                                                                                                                           'Mensch '
                                                                                                                                                                           'braucht '
                                                                                                                                                                           'je '
                                                                                                                                                                           'deine '
                                                                                                                                                                           'Seed-Phrase '
                                                                                                                                                                           'oder '
                                                                                                                                                                           'deinen '
                                                                                                                                                                           'privaten '
                                                                                                                                                                           'Schlüssel: '
                                                                                                                                                                           'kein '
                                                                                                                                                                           'Freund, '
                                                                                                                                                                           'kein '
                                                                                                                                                                           'Helfer, '
                                                                                                                                                                           'kein '
                                                                                                                                                                           'Spiel, '
                                                                                                                                                                           'kein '
                                                                                                                                                                           '„Support-Team“. '
                                                                                                                                                                           'Wer '
                                                                                                                                                                           'danach '
                                                                                                                                                                           'fragt, '
                                                                                                                                                                           'will '
                                                                                                                                                                           'dich '
                                                                                                                                                                           'austricksen!',
 'Which grown-ups can you always ask when a message feels strange?': 'Welche Erwachsenen kannst du immer fragen, wenn '
                                                                     'eine Nachricht komisch ist?',
 'Scam (rule {})': 'Betrug (Regel {})',
 "All five scams were Craig in disguise! The safe messages come from people you know, don't rush you and never ask for anything secret. Your piggy's QR code only lets people pay you.": 'Alle '
                                                                                                                                                                                         'fünf '
                                                                                                                                                                                         'Betrugsnachrichten '
                                                                                                                                                                                         'waren '
                                                                                                                                                                                         'Craig '
                                                                                                                                                                                         'in '
                                                                                                                                                                                         'Verkleidung! '
                                                                                                                                                                                         'Die '
                                                                                                                                                                                         'sicheren '
                                                                                                                                                                                         'Nachrichten '
                                                                                                                                                                                         'kommen '
                                                                                                                                                                                         'von '
                                                                                                                                                                                         'Menschen, '
                                                                                                                                                                                         'die '
                                                                                                                                                                                         'du '
                                                                                                                                                                                         'kennst. '
                                                                                                                                                                                         'Sie '
                                                                                                                                                                                         'hetzen '
                                                                                                                                                                                         'dich '
                                                                                                                                                                                         'nicht '
                                                                                                                                                                                         'und '
                                                                                                                                                                                         'fragen '
                                                                                                                                                                                         'nie '
                                                                                                                                                                                         'nach '
                                                                                                                                                                                         'etwas '
                                                                                                                                                                                         'Geheimem. '
                                                                                                                                                                                         'Mit '
                                                                                                                                                                                         'dem '
                                                                                                                                                                                         'QR-Code '
                                                                                                                                                                                         'deines '
                                                                                                                                                                                         'Schweinchens '
                                                                                                                                                                                         'können '
                                                                                                                                                                                         'andere '
                                                                                                                                                                                         'dir '
                                                                                                                                                                                         'nur '
                                                                                                                                                                                         'Sats '
                                                                                                                                                                                         'schicken.',
 'Bitcoin game': 'Bitcoin-Spiel',
 'Miners race to add the next block of payments. Nobody can work out the winning number: they just keep trying. Race like a miner, with dice!': 'Miner '
                                                                                                                                                'wetteifern '
                                                                                                                                                'um '
                                                                                                                                                'den '
                                                                                                                                                'nächsten '
                                                                                                                                                'Block '
                                                                                                                                                'mit '
                                                                                                                                                'Zahlungen. '
                                                                                                                                                'Niemand '
                                                                                                                                                'kann '
                                                                                                                                                'die '
                                                                                                                                                'Gewinnzahl '
                                                                                                                                                'ausrechnen: '
                                                                                                                                                'Sie '
                                                                                                                                                'probieren '
                                                                                                                                                'einfach '
                                                                                                                                                'weiter. '
                                                                                                                                                'Würfle '
                                                                                                                                                'mit!',
 '1. How to play (2 or more miners)': "1. So geht's (2 oder mehr Miner)",
 'Block!': 'Block!',
 'Every miner needs two dice and a miner name: a hero or a nym.': 'Jeder Miner braucht zwei Würfel und einen '
                                                                  'Miner-Namen: einen Helden oder einen Nym.',
 'Shout "Roll!" All miners roll both dice at the same time. Each roll is one try, like a lottery ticket.': 'Einer ruft '
                                                                                                           '„Würfeln!“ '
                                                                                                           'Alle Miner '
                                                                                                           'würfeln '
                                                                                                           'gleichzeitig '
                                                                                                           'mit beiden '
                                                                                                           'Würfeln. '
                                                                                                           'Jeder Wurf '
                                                                                                           'ist ein '
                                                                                                           'Versuch, '
                                                                                                           'wie ein '
                                                                                                           'Los bei '
                                                                                                           'einer '
                                                                                                           'Verlosung.',
 'Is your total at or under the target (start with 4 or less)? You found the block! Everyone checks your dice with one quick look.': 'Ist '
                                                                                                                                     'deine '
                                                                                                                                     'Summe '
                                                                                                                                     'gleich '
                                                                                                                                     'oder '
                                                                                                                                     'kleiner '
                                                                                                                                     'als '
                                                                                                                                     'die '
                                                                                                                                     'Zielzahl '
                                                                                                                                     '(am '
                                                                                                                                     'Anfang '
                                                                                                                                     '4 '
                                                                                                                                     'oder '
                                                                                                                                     'weniger)? '
                                                                                                                                     'Dann '
                                                                                                                                     'hast '
                                                                                                                                     'du '
                                                                                                                                     'den '
                                                                                                                                     'Block '
                                                                                                                                     'gefunden! '
                                                                                                                                     'Alle '
                                                                                                                                     'prüfen '
                                                                                                                                     'deine '
                                                                                                                                     'Würfel '
                                                                                                                                     'mit '
                                                                                                                                     'einem '
                                                                                                                                     'schnellen '
                                                                                                                                     'Blick.',
 'Nobody found it? All roll again. Two winners at once? Only they keep rolling until one of them wins alone.': 'Keiner '
                                                                                                               'hat '
                                                                                                               'ihn '
                                                                                                               'gefunden? '
                                                                                                               'Alle '
                                                                                                               'würfeln '
                                                                                                               'noch '
                                                                                                               'mal. '
                                                                                                               'Zwei '
                                                                                                               'Gewinner '
                                                                                                               'auf '
                                                                                                               'einmal? '
                                                                                                               'Nur '
                                                                                                               'sie '
                                                                                                               'würfeln '
                                                                                                               'weiter, '
                                                                                                               'bis '
                                                                                                               'einer '
                                                                                                               'allein '
                                                                                                               'gewinnt.',
 'The winner adds the block and earns the reward. Fill in the race table!': 'Der Gewinner hängt den Block an und '
                                                                            'verdient die Belohnung. Trag alles in die '
                                                                            'Renntabelle ein!',
 'Keep a steady pace! Blocks found on the first roll again and again? Make the target 1 smaller (not below 2). A block took more than 8 rolls? Make it 1 bigger. Bitcoin does this too, every 2,016 blocks.': 'Halte '
                                                                                                                                                                                                              'das '
                                                                                                                                                                                                              'Tempo '
                                                                                                                                                                                                              'gleich! '
                                                                                                                                                                                                              'Wird '
                                                                                                                                                                                                              'der '
                                                                                                                                                                                                              'Block '
                                                                                                                                                                                                              'immer '
                                                                                                                                                                                                              'wieder '
                                                                                                                                                                                                              'beim '
                                                                                                                                                                                                              'ersten '
                                                                                                                                                                                                              'Wurf '
                                                                                                                                                                                                              'gefunden? '
                                                                                                                                                                                                              'Mach '
                                                                                                                                                                                                              'die '
                                                                                                                                                                                                              'Zielzahl '
                                                                                                                                                                                                              '1 '
                                                                                                                                                                                                              'kleiner '
                                                                                                                                                                                                              '(nicht '
                                                                                                                                                                                                              'unter '
                                                                                                                                                                                                              '2). '
                                                                                                                                                                                                              'Hat '
                                                                                                                                                                                                              'ein '
                                                                                                                                                                                                              'Block '
                                                                                                                                                                                                              'mehr '
                                                                                                                                                                                                              'als '
                                                                                                                                                                                                              '8 '
                                                                                                                                                                                                              'Würfe '
                                                                                                                                                                                                              'gebraucht? '
                                                                                                                                                                                                              'Mach '
                                                                                                                                                                                                              'sie '
                                                                                                                                                                                                              '1 '
                                                                                                                                                                                                              'größer. '
                                                                                                                                                                                                              'Bitcoin '
                                                                                                                                                                                                              'macht '
                                                                                                                                                                                                              'das '
                                                                                                                                                                                                              'auch, '
                                                                                                                                                                                                              'alle '
                                                                                                                                                                                                              '2.016 '
                                                                                                                                                                                                              'Blöcke.',
 'a) How many different ways can two dice land? (6 x 6)': 'a) Auf wie viele verschiedene Arten können zwei Würfel '
                                                          'fallen? (6 x 6)',
 'b) How many of those ways give a total of 4 or less? Colour them in the grid!': 'b) Wie viele davon ergeben zusammen '
                                                                                  '4 oder weniger? Mal sie im Gitter '
                                                                                  'aus!',
 'c) So about 1 roll in how many wins the block?': 'c) Etwa 1 von wie vielen Würfen gewinnt also den Block?',
 'd) The target changes to 3 or less. How many winning ways now? Do blocks come faster or slower?': 'd) Die Zielzahl '
                                                                                                    'wird 3 oder '
                                                                                                    'weniger. Wie '
                                                                                                    'viele Gewinnwürfe '
                                                                                                    'gibt es jetzt? '
                                                                                                    'Kommen die Blöcke '
                                                                                                    'schneller oder '
                                                                                                    'langsamer?',
 'e) Hodlnaut rolls 2 pairs of dice every time, Piggy rolls 1 pair. Who is more likely to find the block? Can Piggy still win?': 'e) '
                                                                                                                                 'Hodlnaut '
                                                                                                                                 'würfelt '
                                                                                                                                 'jedes '
                                                                                                                                 'Mal '
                                                                                                                                 'mit '
                                                                                                                                 '2 '
                                                                                                                                 'Würfelpaaren, '
                                                                                                                                 'Piggy '
                                                                                                                                 'mit '
                                                                                                                                 '1 '
                                                                                                                                 'Paar. '
                                                                                                                                 'Wer '
                                                                                                                                 'hat '
                                                                                                                                 'die '
                                                                                                                                 'besseren '
                                                                                                                                 'Chancen, '
                                                                                                                                 'den '
                                                                                                                                 'Block '
                                                                                                                                 'zu '
                                                                                                                                 'finden? '
                                                                                                                                 'Kann '
                                                                                                                                 'Piggy '
                                                                                                                                 'trotzdem '
                                                                                                                                 'gewinnen?',
 'f) Craig shouts "Block!" with a 5 and a 2. The target is 4 or less. Is his block OK?': 'f) Craig ruft „Block!“ mit '
                                                                                         'einer 5 und einer 2. Die '
                                                                                         'Zielzahl ist 4 oder weniger. '
                                                                                         'Ist sein Block in Ordnung?',
 "Real miners' computers make trillions of tries every second. The first to find a winning number adds the block. Checking it takes one quick look!": 'Echte '
                                                                                                                                                      'Miner-Computer '
                                                                                                                                                      'machen '
                                                                                                                                                      'Billionen '
                                                                                                                                                      'Versuche '
                                                                                                                                                      'pro '
                                                                                                                                                      'Sekunde. '
                                                                                                                                                      'Wer '
                                                                                                                                                      'zuerst '
                                                                                                                                                      'eine '
                                                                                                                                                      'Gewinnzahl '
                                                                                                                                                      'findet, '
                                                                                                                                                      'hängt '
                                                                                                                                                      'den '
                                                                                                                                                      'Block '
                                                                                                                                                      'an. '
                                                                                                                                                      'Prüfen '
                                                                                                                                                      'geht '
                                                                                                                                                      'mit '
                                                                                                                                                      'einem '
                                                                                                                                                      'Blick!',
 'How could everyone tell that the winner was not cheating?': 'Woran konnten alle sehen, dass der Gewinner nicht '
                                                              'geschummelt hat?',
 'Block': 'Block',
 'Target': 'Ziel',
 'Who found it? (nym or hero)': 'Wer hat ihn gefunden? (Nym oder Held)',
 'Rolls it took': 'Anzahl Würfe',
 '4 or less': '4 oder weniger',
 'The 36 ways to roll two dice': 'Die 36 Würfe mit zwei Würfeln',
 '2. Dice detective': '2. Würfeldetektiv',
 "1) Every race is different, so any table is right!  2) a) {} ways  b) {} ({}): the top-left corner of the grid  c) about 1 in {}  d) {} ways, so blocks come slower  e) Hodlnaut, because he makes 2 tries every time (an {} in 36 chance, Piggy's is {} in 36). But Piggy can still win: every single roll can be a winner!  f) No! {} + {} = {}, more than {}. One quick look shows it.": '1) '
                                                                                                                                                                                                                                                                                                                                                                                              'Jedes '
                                                                                                                                                                                                                                                                                                                                                                                              'Rennen '
                                                                                                                                                                                                                                                                                                                                                                                              'ist '
                                                                                                                                                                                                                                                                                                                                                                                              'anders, '
                                                                                                                                                                                                                                                                                                                                                                                              'also '
                                                                                                                                                                                                                                                                                                                                                                                              'ist '
                                                                                                                                                                                                                                                                                                                                                                                              'jede '
                                                                                                                                                                                                                                                                                                                                                                                              'Tabelle '
                                                                                                                                                                                                                                                                                                                                                                                              'richtig!  '
                                                                                                                                                                                                                                                                                                                                                                                              '2) '
                                                                                                                                                                                                                                                                                                                                                                                              'a) '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'Arten  '
                                                                                                                                                                                                                                                                                                                                                                                              'b) '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              '({}): '
                                                                                                                                                                                                                                                                                                                                                                                              'die '
                                                                                                                                                                                                                                                                                                                                                                                              'Ecke '
                                                                                                                                                                                                                                                                                                                                                                                              'oben '
                                                                                                                                                                                                                                                                                                                                                                                              'links '
                                                                                                                                                                                                                                                                                                                                                                                              'im '
                                                                                                                                                                                                                                                                                                                                                                                              'Gitter  '
                                                                                                                                                                                                                                                                                                                                                                                              'c) '
                                                                                                                                                                                                                                                                                                                                                                                              'etwa '
                                                                                                                                                                                                                                                                                                                                                                                              '1 '
                                                                                                                                                                                                                                                                                                                                                                                              'von '
                                                                                                                                                                                                                                                                                                                                                                                              '{}  '
                                                                                                                                                                                                                                                                                                                                                                                              'd) '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'Arten, '
                                                                                                                                                                                                                                                                                                                                                                                              'also '
                                                                                                                                                                                                                                                                                                                                                                                              'kommen '
                                                                                                                                                                                                                                                                                                                                                                                              'die '
                                                                                                                                                                                                                                                                                                                                                                                              'Blöcke '
                                                                                                                                                                                                                                                                                                                                                                                              'langsamer  '
                                                                                                                                                                                                                                                                                                                                                                                              'e) '
                                                                                                                                                                                                                                                                                                                                                                                              'Hodlnaut, '
                                                                                                                                                                                                                                                                                                                                                                                              'weil '
                                                                                                                                                                                                                                                                                                                                                                                              'er '
                                                                                                                                                                                                                                                                                                                                                                                              'jedes '
                                                                                                                                                                                                                                                                                                                                                                                              'Mal '
                                                                                                                                                                                                                                                                                                                                                                                              '2 '
                                                                                                                                                                                                                                                                                                                                                                                              'Versuche '
                                                                                                                                                                                                                                                                                                                                                                                              'hat '
                                                                                                                                                                                                                                                                                                                                                                                              '(eine '
                                                                                                                                                                                                                                                                                                                                                                                              'Chance '
                                                                                                                                                                                                                                                                                                                                                                                              'von '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'aus '
                                                                                                                                                                                                                                                                                                                                                                                              '36, '
                                                                                                                                                                                                                                                                                                                                                                                              'bei '
                                                                                                                                                                                                                                                                                                                                                                                              'Piggy '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'aus '
                                                                                                                                                                                                                                                                                                                                                                                              '36). '
                                                                                                                                                                                                                                                                                                                                                                                              'Aber '
                                                                                                                                                                                                                                                                                                                                                                                              'Piggy '
                                                                                                                                                                                                                                                                                                                                                                                              'kann '
                                                                                                                                                                                                                                                                                                                                                                                              'trotzdem '
                                                                                                                                                                                                                                                                                                                                                                                              'gewinnen: '
                                                                                                                                                                                                                                                                                                                                                                                              'Jeder '
                                                                                                                                                                                                                                                                                                                                                                                              'einzelne '
                                                                                                                                                                                                                                                                                                                                                                                              'Wurf '
                                                                                                                                                                                                                                                                                                                                                                                              'kann '
                                                                                                                                                                                                                                                                                                                                                                                              'ein '
                                                                                                                                                                                                                                                                                                                                                                                              'Gewinner '
                                                                                                                                                                                                                                                                                                                                                                                              'sein!  '
                                                                                                                                                                                                                                                                                                                                                                                              'f) '
                                                                                                                                                                                                                                                                                                                                                                                              'Nein! '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              '+ '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              '= '
                                                                                                                                                                                                                                                                                                                                                                                              '{}, '
                                                                                                                                                                                                                                                                                                                                                                                              'mehr '
                                                                                                                                                                                                                                                                                                                                                                                              'als '
                                                                                                                                                                                                                                                                                                                                                                                              '{}. '
                                                                                                                                                                                                                                                                                                                                                                                              'Ein '
                                                                                                                                                                                                                                                                                                                                                                                              'schneller '
                                                                                                                                                                                                                                                                                                                                                                                              'Blick '
                                                                                                                                                                                                                                                                                                                                                                                              'zeigt '
                                                                                                                                                                                                                                                                                                                                                                                              'es.',
 'Be a miner': 'Sei ein Miner',
 '1. Fill your block': '1. Füll deinen Block',
 'About every 10 minutes, a miner adds a new block of payments to the chain. Today YOU are the miner! 8 slips wait in the mempool, the waiting room. Your block has room for 4. Miners keep the fees, and all slips are the same size, so they pick the highest fees. Circle your 4!': 'Etwa '
                                                                                                                                                                                                                                                                                       'alle '
                                                                                                                                                                                                                                                                                       '10 '
                                                                                                                                                                                                                                                                                       'Minuten '
                                                                                                                                                                                                                                                                                       'hängt '
                                                                                                                                                                                                                                                                                       'ein '
                                                                                                                                                                                                                                                                                       'Miner '
                                                                                                                                                                                                                                                                                       'einen '
                                                                                                                                                                                                                                                                                       'neuen '
                                                                                                                                                                                                                                                                                       'Block '
                                                                                                                                                                                                                                                                                       'an '
                                                                                                                                                                                                                                                                                       'die '
                                                                                                                                                                                                                                                                                       'Kette. '
                                                                                                                                                                                                                                                                                       'Heute '
                                                                                                                                                                                                                                                                                       'bist '
                                                                                                                                                                                                                                                                                       'DU '
                                                                                                                                                                                                                                                                                       'der '
                                                                                                                                                                                                                                                                                       'Miner! '
                                                                                                                                                                                                                                                                                       '8 '
                                                                                                                                                                                                                                                                                       'Zettel '
                                                                                                                                                                                                                                                                                       'warten '
                                                                                                                                                                                                                                                                                       'im '
                                                                                                                                                                                                                                                                                       'Mempool, '
                                                                                                                                                                                                                                                                                       'dem '
                                                                                                                                                                                                                                                                                       'Wartezimmer. '
                                                                                                                                                                                                                                                                                       'In '
                                                                                                                                                                                                                                                                                       'deinen '
                                                                                                                                                                                                                                                                                       'Block '
                                                                                                                                                                                                                                                                                       'passen '
                                                                                                                                                                                                                                                                                       '4. '
                                                                                                                                                                                                                                                                                       'Der '
                                                                                                                                                                                                                                                                                       'Miner '
                                                                                                                                                                                                                                                                                       'bekommt '
                                                                                                                                                                                                                                                                                       'die '
                                                                                                                                                                                                                                                                                       'Gebühren, '
                                                                                                                                                                                                                                                                                       'und '
                                                                                                                                                                                                                                                                                       'alle '
                                                                                                                                                                                                                                                                                       'Zettel '
                                                                                                                                                                                                                                                                                       'sind '
                                                                                                                                                                                                                                                                                       'gleich '
                                                                                                                                                                                                                                                                                       'groß, '
                                                                                                                                                                                                                                                                                       'also '
                                                                                                                                                                                                                                                                                       'nimmt '
                                                                                                                                                                                                                                                                                       'er '
                                                                                                                                                                                                                                                                                       'die '
                                                                                                                                                                                                                                                                                       'höchsten. '
                                                                                                                                                                                                                                                                                       'Kreise '
                                                                                                                                                                                                                                                                                       'deine '
                                                                                                                                                                                                                                                                                       '4 '
                                                                                                                                                                                                                                                                                       'ein!',
 '{0} pays {1}': '{0} zahlt {1}',
 '{0} sats': '{0} Sats',
 'fee: {0} sats': 'Gebühr: {0} Sats',
 'My block holds slips:': 'Zettel in meinem Block:',
 'Total fees:': 'Gebühren gesamt:',
 '2. Who broke the chain?': '2. Wer hat die Kette zerbrochen?',
 'Each block writes down the fingerprint of the block before it: that links the blocks into a chain! Our toy fingerprint is easy: add up all the sats in the block. But Craig the trickster rat sneakily changed one slip in an old block, to get more sats...': 'Jeder '
                                                                                                                                                                                                                                                                 'Block '
                                                                                                                                                                                                                                                                 'notiert '
                                                                                                                                                                                                                                                                 'den '
                                                                                                                                                                                                                                                                 'Fingerabdruck '
                                                                                                                                                                                                                                                                 'des '
                                                                                                                                                                                                                                                                 'Blocks '
                                                                                                                                                                                                                                                                 'davor: '
                                                                                                                                                                                                                                                                 'So '
                                                                                                                                                                                                                                                                 'entsteht '
                                                                                                                                                                                                                                                                 'eine '
                                                                                                                                                                                                                                                                 'Kette! '
                                                                                                                                                                                                                                                                 'Unser '
                                                                                                                                                                                                                                                                 'Spiel-Fingerabdruck '
                                                                                                                                                                                                                                                                 'ist '
                                                                                                                                                                                                                                                                 'einfach: '
                                                                                                                                                                                                                                                                 'Zähl '
                                                                                                                                                                                                                                                                 'alle '
                                                                                                                                                                                                                                                                 'Sats '
                                                                                                                                                                                                                                                                 'im '
                                                                                                                                                                                                                                                                 'Block '
                                                                                                                                                                                                                                                                 'zusammen. '
                                                                                                                                                                                                                                                                 'Aber '
                                                                                                                                                                                                                                                                 'Craig, '
                                                                                                                                                                                                                                                                 'die '
                                                                                                                                                                                                                                                                 'Schwindler-Ratte, '
                                                                                                                                                                                                                                                                 'hat '
                                                                                                                                                                                                                                                                 'heimlich '
                                                                                                                                                                                                                                                                 'einen '
                                                                                                                                                                                                                                                                 'Zettel '
                                                                                                                                                                                                                                                                 'in '
                                                                                                                                                                                                                                                                 'einem '
                                                                                                                                                                                                                                                                 'alten '
                                                                                                                                                                                                                                                                 'Block '
                                                                                                                                                                                                                                                                 'geändert...',
 'Block {0}': 'Block {0}',
 'The very first block!': 'Der allererste Block!',
 'Fingerprint of block {0}: {1}': 'Fingerabdruck von Block {0}: {1}',
 'Fingerprint:': 'Fingerabdruck:',
 "a) Add up each block's sats: write its fingerprint in the box.  b) Circle the broken link!": 'a) Schreib in jedes '
                                                                                               'Kästchen die Summe der '
                                                                                               'Sats.  b) Kreise das '
                                                                                               'kaputte Glied ein!',
 'c) Which slip did Craig change?': 'c) Welchen Zettel hat Craig geändert?',
 'BONUS: The miner of a new block also gets brand-new bitcoin, the block reward, plus all the fees. The reward started at 50 bitcoin and halves every 210,000 blocks. Fill in the next two steps!': 'BONUS: '
                                                                                                                                                                                                    'Der '
                                                                                                                                                                                                    'Miner '
                                                                                                                                                                                                    'bekommt '
                                                                                                                                                                                                    'auch '
                                                                                                                                                                                                    'neue '
                                                                                                                                                                                                    'Bitcoin '
                                                                                                                                                                                                    'und '
                                                                                                                                                                                                    'alle '
                                                                                                                                                                                                    'Gebühren. '
                                                                                                                                                                                                    'Die '
                                                                                                                                                                                                    'Blockbelohnung '
                                                                                                                                                                                                    'war '
                                                                                                                                                                                                    'erst '
                                                                                                                                                                                                    '50 '
                                                                                                                                                                                                    'Bitcoin '
                                                                                                                                                                                                    'und '
                                                                                                                                                                                                    'halbiert '
                                                                                                                                                                                                    'sich '
                                                                                                                                                                                                    'alle '
                                                                                                                                                                                                    '210.000 '
                                                                                                                                                                                                    'Blöcke. '
                                                                                                                                                                                                    'Füll '
                                                                                                                                                                                                    'die '
                                                                                                                                                                                                    'nächsten '
                                                                                                                                                                                                    'zwei '
                                                                                                                                                                                                    'Stufen '
                                                                                                                                                                                                    'aus!',
 'When would you pay a bigger fee to get into the next block, and when could you wait?': 'Wann würdest du eine höhere '
                                                                                         'Gebühr zahlen, und wann '
                                                                                         'könntest du warten?',
 'Change an old block and its fingerprint changes, so the next link breaks. Real fingerprints (hashes) also cover the note, so fixing that note breaks the link after it, all the way to the newest block. Thousands of computers check every link, so everyone would notice!': 'Ein '
                                                                                                                                                                                                                                                                                'geänderter '
                                                                                                                                                                                                                                                                                'Block '
                                                                                                                                                                                                                                                                                'hat '
                                                                                                                                                                                                                                                                                'einen '
                                                                                                                                                                                                                                                                                'neuen '
                                                                                                                                                                                                                                                                                'Fingerabdruck: '
                                                                                                                                                                                                                                                                                'Das '
                                                                                                                                                                                                                                                                                'nächste '
                                                                                                                                                                                                                                                                                'Glied '
                                                                                                                                                                                                                                                                                'zerbricht. '
                                                                                                                                                                                                                                                                                'Echte '
                                                                                                                                                                                                                                                                                'Fingerabdrücke '
                                                                                                                                                                                                                                                                                '(Hashes) '
                                                                                                                                                                                                                                                                                'zählen '
                                                                                                                                                                                                                                                                                'auch '
                                                                                                                                                                                                                                                                                'die '
                                                                                                                                                                                                                                                                                'Notiz '
                                                                                                                                                                                                                                                                                'mit. '
                                                                                                                                                                                                                                                                                'Bessert '
                                                                                                                                                                                                                                                                                'man '
                                                                                                                                                                                                                                                                                'sie '
                                                                                                                                                                                                                                                                                'aus, '
                                                                                                                                                                                                                                                                                'zerbricht '
                                                                                                                                                                                                                                                                                'das '
                                                                                                                                                                                                                                                                                'Glied '
                                                                                                                                                                                                                                                                                'danach, '
                                                                                                                                                                                                                                                                                'bis '
                                                                                                                                                                                                                                                                                'zum '
                                                                                                                                                                                                                                                                                'neuesten '
                                                                                                                                                                                                                                                                                'Block. '
                                                                                                                                                                                                                                                                                'Tausende '
                                                                                                                                                                                                                                                                                'Computer '
                                                                                                                                                                                                                                                                                'prüfen '
                                                                                                                                                                                                                                                                                'jedes '
                                                                                                                                                                                                                                                                                'Glied!',
 '1) Slips {0} (fees {1} = {2} sats). Slip {3} moves the most sats, but its fee is only {4}, so it waits for a later block.  2) a) {5}  b) The link between block {6} and block {7}: block {7} wrote down {8}, but block {6} now adds up to {9}.  c) Craig changed the slip "{10} pays {11}" in block {12}: it said {13} sats, and he made it {14}.  Bonus: {15} and {16}': '1) '
                                                                                                                                                                                                                                                                                                                                                                            'Zettel '
                                                                                                                                                                                                                                                                                                                                                                            '{0} '
                                                                                                                                                                                                                                                                                                                                                                            '(Gebühren '
                                                                                                                                                                                                                                                                                                                                                                            '{1} '
                                                                                                                                                                                                                                                                                                                                                                            '= '
                                                                                                                                                                                                                                                                                                                                                                            '{2} '
                                                                                                                                                                                                                                                                                                                                                                            'Sats). '
                                                                                                                                                                                                                                                                                                                                                                            'Zettel '
                                                                                                                                                                                                                                                                                                                                                                            '{3} '
                                                                                                                                                                                                                                                                                                                                                                            'bewegt '
                                                                                                                                                                                                                                                                                                                                                                            'die '
                                                                                                                                                                                                                                                                                                                                                                            'meisten '
                                                                                                                                                                                                                                                                                                                                                                            'Sats, '
                                                                                                                                                                                                                                                                                                                                                                            'aber '
                                                                                                                                                                                                                                                                                                                                                                            'seine '
                                                                                                                                                                                                                                                                                                                                                                            'Gebühr '
                                                                                                                                                                                                                                                                                                                                                                            'ist '
                                                                                                                                                                                                                                                                                                                                                                            'nur '
                                                                                                                                                                                                                                                                                                                                                                            '{4}, '
                                                                                                                                                                                                                                                                                                                                                                            'also '
                                                                                                                                                                                                                                                                                                                                                                            'wartet '
                                                                                                                                                                                                                                                                                                                                                                            'er '
                                                                                                                                                                                                                                                                                                                                                                            'auf '
                                                                                                                                                                                                                                                                                                                                                                            'einen '
                                                                                                                                                                                                                                                                                                                                                                            'späteren '
                                                                                                                                                                                                                                                                                                                                                                            'Block.  '
                                                                                                                                                                                                                                                                                                                                                                            '2) '
                                                                                                                                                                                                                                                                                                                                                                            'a) '
                                                                                                                                                                                                                                                                                                                                                                            '{5}  '
                                                                                                                                                                                                                                                                                                                                                                            'b) '
                                                                                                                                                                                                                                                                                                                                                                            'Das '
                                                                                                                                                                                                                                                                                                                                                                            'Glied '
                                                                                                                                                                                                                                                                                                                                                                            'zwischen '
                                                                                                                                                                                                                                                                                                                                                                            'Block '
                                                                                                                                                                                                                                                                                                                                                                            '{6} '
                                                                                                                                                                                                                                                                                                                                                                            'und '
                                                                                                                                                                                                                                                                                                                                                                            'Block '
                                                                                                                                                                                                                                                                                                                                                                            '{7}: '
                                                                                                                                                                                                                                                                                                                                                                            'Block '
                                                                                                                                                                                                                                                                                                                                                                            '{7} '
                                                                                                                                                                                                                                                                                                                                                                            'hat '
                                                                                                                                                                                                                                                                                                                                                                            '{8} '
                                                                                                                                                                                                                                                                                                                                                                            'notiert, '
                                                                                                                                                                                                                                                                                                                                                                            'aber '
                                                                                                                                                                                                                                                                                                                                                                            'Block '
                                                                                                                                                                                                                                                                                                                                                                            '{6} '
                                                                                                                                                                                                                                                                                                                                                                            'ergibt '
                                                                                                                                                                                                                                                                                                                                                                            'jetzt '
                                                                                                                                                                                                                                                                                                                                                                            '{9}.  '
                                                                                                                                                                                                                                                                                                                                                                            'c) '
                                                                                                                                                                                                                                                                                                                                                                            'Craig '
                                                                                                                                                                                                                                                                                                                                                                            'hat '
                                                                                                                                                                                                                                                                                                                                                                            'den '
                                                                                                                                                                                                                                                                                                                                                                            'Zettel '
                                                                                                                                                                                                                                                                                                                                                                            '„{10} '
                                                                                                                                                                                                                                                                                                                                                                            'zahlt '
                                                                                                                                                                                                                                                                                                                                                                            '{11}“ '
                                                                                                                                                                                                                                                                                                                                                                            'in '
                                                                                                                                                                                                                                                                                                                                                                            'Block '
                                                                                                                                                                                                                                                                                                                                                                            '{12} '
                                                                                                                                                                                                                                                                                                                                                                            'geändert: '
                                                                                                                                                                                                                                                                                                                                                                            'Da '
                                                                                                                                                                                                                                                                                                                                                                            'standen '
                                                                                                                                                                                                                                                                                                                                                                            '{13} '
                                                                                                                                                                                                                                                                                                                                                                            'Sats, '
                                                                                                                                                                                                                                                                                                                                                                            'und '
                                                                                                                                                                                                                                                                                                                                                                            'er '
                                                                                                                                                                                                                                                                                                                                                                            'hat '
                                                                                                                                                                                                                                                                                                                                                                            '{14} '
                                                                                                                                                                                                                                                                                                                                                                            'daraus '
                                                                                                                                                                                                                                                                                                                                                                            'gemacht.  '
                                                                                                                                                                                                                                                                                                                                                                            'Bonus: '
                                                                                                                                                                                                                                                                                                                                                                            '{15} '
                                                                                                                                                                                                                                                                                                                                                                            'und '
                                                                                                                                                                                                                                                                                                                                                                            '{16}'})
SRC += [('SCARCE_YN = ("no", "yes")', 'SCARCE_YN = ("nein", "ja")'),
 ('SCARCE_UNITS = ("sats", "bitcoin", "sats")', 'SCARCE_UNITS = ("Sats", "Bitcoin", "Sats")'),
 ('BLOCK_DEC = "."', 'BLOCK_DEC = ","'),
 ('BLOCK_SATS = "sats"', 'BLOCK_SATS = "Sats"')]

TR['Super-smart, Lightning hero!'] = 'Superschlau, Lightning-Held!'
