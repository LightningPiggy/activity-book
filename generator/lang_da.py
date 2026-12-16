"""Danish text for the Lightning Piggy book.

TR maps each English string in book.py to its Danish text. SRC lists bits of book.py code
(f-strings, word lists, puzzle words) that are replaced as code. build_da.py applies both."""

TR = {
    'TALK ABOUT IT AT HOME':
        'SNAK OM DET DERHJEMME',
    'Answers (part 4)':
        'Svar (del 4)',
    'The White Rabbit':
        'Den Hvide Kanin',
    'Age 6+':
        'Alder 6+',
    'Age 9+':
        'Alder 9+',
    'Age 12+':
        'Alder 12+',
    'Lightning Piggy · Colour, Puzzle & Learn Book':
        'Lightning Piggy · Farvelæg, løs & lær',
    'Colour, Puzzle & Learn Book':
        'Farvelæg, løs & lær',
    'Colouring pages · Mazes · Word searches · Sats maths':
        'Malesider · Labyrinter · Ordjagt · Sats-matematik',
    'Secret codes · Sudoku · A treasure map · and more!':
        'Hemmelige koder · Sudoku · Et skattekort · og meget mere!',
    'For smart savers aged 6-14':
        'For kloge sparere på 6-14 år',
    'Starring the heroes of lightningpiggy.com':
        'Med heltene fra lightningpiggy.com',
    'This book belongs to...':
        'Denne bog tilhører...',
    'Hello, hero!':
        'Hej, helt!',
    'My nym:':
        'Mit nym:',
    'My favourite hero:':
        'Min yndlingshelt:',
    'A nym is a made-up name for the internet: no real name needed!':
        'Et nym er et opdigtet navn til internettet: intet rigtigt navn nødvendigt!',
    'Nym idea: colour + animal + lucky number, like PinkPanther21.':
        'Nym-idé: farve + dyr + lykketal, fx LyserødPanter21.',
    'Keep your real name, school, address and birthday out of it.':
        'Hold dit rigtige navn, skole, adresse og fødselsdag ude af det.',
    'What is Lightning Piggy?':
        'Hvad er Lightning Piggy?',
    'Lightning Piggy is a real piggy bank for the digital age! It is a little screen that shows how many sats you have saved. Sats are tiny pieces of a bitcoin, and you can earn them from pocket money, homework and chores. Lightning Piggy is open source: it is built by friendly volunteers, and families can even build their own one together.':
        'Lightning Piggy er en rigtig sparegris til den digitale tidsalder! Det er en lille skærm, der viser, hvor mange sats du har sparet. Sats er bittesmå stykker af en bitcoin, og du kan tjene dem med lommepenge, lektier og pligter. Lightning Piggy er open source: den er bygget af venlige frivillige, og familier kan endda bygge deres egen sammen.',
    'How to use this book':
        'Sådan bruger du bogen',
    'Colour the heroes, solve the puzzles and learn about saving. Every puzzle shows how tricky it is:':
        'Farvelæg heltene, løs opgaverne og lær om at spare op. Hver opgave viser, hvor svær den er:',
    'Easy-peasy: great for ages 6 and up':
        'Let som en leg: god fra 6 år',
    'Getting tricky: great for ages 9 and up':
        'Lidt svær: god fra 9 år',
    'Brain-buster: great for ages 12 and up':
        'Hjernevrider: god fra 12 år',
    "Younger heroes can team up with a big brother, sister or grown-up for the harder ones. The answers are at the back of the book... but no peeking until you've tried!":
        'Yngre helte kan slå sig sammen med en storebror, storesøster eller en voksen om de svære opgaver. Svarene står bagerst i bogen... men ingen kigning, før du har prøvet!',
    'Draw your Lightning hero avatar!':
        'Tegn din Lightning-helteavatar!',
    'Online, cypherpunks use a cartoon avatar, not a photo of their face.':
        'På nettet bruger cypherpunks en tegnet avatar, ikke et billede af deres ansigt.',
    'Lightning Piggy was born on a huge, crowded farm. He and his family were packed in tight, with no room to run and play, and they were never free.':
        'Lightning Piggy blev født på en kæmpestor, overfyldt gård. Han og hans familie stod tæt pakket, uden plads til at løbe og lege, og de var aldrig frie.',
    'One night, as a truck carried him away, a massive thunderstorm rolled in. CRACK! Lightning struck the truck! The little pig ran free, and the farmer chased him into a dark forest.':
        'En nat, mens en lastbil kørte ham væk, kom et voldsomt tordenvejr. KRAK! Lynet slog ned i lastbilen! Den lille gris slap fri, og bonden jagtede ham ind i en mørk skov.',
    'To escape, he dived down a rabbit hole. He heard voices outside, so he kept on running, deeper and deeper. It turned out the hole was very deep indeed!':
        'For at slippe væk dykkede han ned i et kaninhul. Han hørte stemmer udenfor, så han blev ved med at løbe, dybere og dybere. Det viste sig, at hullet var meget, meget dybt!',
    'Down in the dark he saw a floating figure: a space cat called Hodlnaut! Hodlnaut gave him a headlight in the shape of a lightning bolt, so that he could find the way.':
        'Nede i mørket så han en svævende skikkelse: en rumkat ved navn Hodlnaut! Hodlnaut gav ham en pandelampe formet som et lyn, så han kunne finde vej.',
    'Next he met a golden monkey called Schifty, who tried to swap the light for a dumb lump of rock. The piggy politely said "No, thank you!" and Schifty swung away on the tree roots.':
        'Derefter mødte han en gylden abe ved navn Schifty, som ville bytte lyset for en dum klump sten. Grisen sagde høfligt "Nej tak!", og Schifty svingede sig væk i trærødderne.',
    'Lost, hungry and scared, the piggy met a rat called Craig. Craig sent him the wrong way: straight towards a nest of killer ants! Uh-oh!':
        'Fortabt, sulten og bange mødte grisen en rotte ved navn Craig. Craig sendte ham den forkerte vej: lige mod en rede af dræbermyrer! Åh nej!',
    'Luckily, an orange-eyed white rabbit who knew the hole well jumped to the rescue. She gave the piggy a map with a route to the secret Chamber of Answers.':
        'Heldigvis sprang en hvid kanin med orange øjne, som kendte hullet godt, til undsætning. Hun gav grisen et kort med vejen til det hemmelige Svarenes Kammer.',
    'Following the map, he found the Chamber of Answers, where two cypherpunks, Satoshi the owl and Hal the panther, were busy writing code.':
        'Han fulgte kortet og fandt Svarenes Kammer, hvor to cypherpunks, uglen Satoshi og panteren Hal, havde travlt med at skrive kode.',
    "They gave Lightning Piggy a brightly coloured songbird called Torogoz, to lead him out to a new world, where everyone is free to live their lives and save for their family's future.":
        'De gav Lightning Piggy en farverig sangfugl ved navn Torogoz, som skulle føre ham ud til en ny verden, hvor alle er frie til at leve deres liv og spare op til familiens fremtid.',
    "Lightning Piggy's Origin Story":
        'Lightning Piggys oprindelseshistorie',
    ' (part 1)':
        ' (del 1)',
    ' (part 2)':
        ' (del 2)',
    'Once upon a time...':
        'Der var engang...',
    'The Beginning :)':
        'Begyndelsen :)',
    'Read the original story at lightningpiggy.com/about/origin-story':
        'Læs den originale historie på lightningpiggy.com/about/origin-story',
    'Meet the Lightning Heroes':
        'Mød Lightning-heltene',
    "Who's who":
        'Hvem er hvem',
    'The Origin Story crew':
        'Holdet fra historien',
    'The Lightning Family':
        'Lightning-familien',
    'Friends of the Piggy':
        'Grisens venner',
    'Piggy Love':
        'Piggy Love',
    'White Rabbit':
        'Den Hvide Kanin',
    'Every hero has a lightning bolt and a sign that says 21,000 sats. You can pick any of them to show on the screen of a real Lightning Piggy! (Kiki, Rufus, Toby and Ubel Owl come from our friends at Ubel Owl Studios.)':
        'Alle helte har et lyn og et skilt, hvor der står 21.000 sats. Du kan vælge hvem som helst af dem til skærmen på en rigtig Lightning Piggy! (Kiki, Rufus, Toby og Ubel Owl kommer fra vores venner hos Ubel Owl Studios.)',
    'Spot the odd one out: one hero in the Origin Story crew is a bit of a trickster. Who is it, and what did he do? (Hint: read part 2 of the story.)':
        'Find den, der ikke passer ind: én af heltene fra historien er lidt af en snydepels. Hvem er det, og hvad gjorde han? (Tip: læs del 2 af historien.)',
    'Colouring page':
        'Malebog',
    'colour guide':
        'farveguide',
    'Dot-to-dot':
        'Prik-til-prik',
    'Dot-to-dot Piggy':
        'Prik-til-prik-Piggy',
    'Join the dots':
        'Forbind prikkerne',
    'Start at 1 and join the dots in order to find our hero. Then colour him in!':
        'Start ved 1, og forbind prikkerne i rækkefølge for at finde vores helt. Farvelæg ham bagefter!',
    'Maze':
        'Labyrint',
    'Chamber of Answers':
        'Svarenes Kammer',
    "Don't listen to Craig:":
        'Lyt ikke til Craig:',
    "there's only ONE way through!":
        'der er kun ÉN vej igennem!',
    'Match the Shadows':
        'Find skyggerne',
    'Matching':
        'Par sammen',
    'Each hero has lost their shadow! Draw a line from each hero to the shadow that matches.':
        'Heltene har mistet deres skygger! Tegn en streg fra hver helt til den skygge, der passer.',
    'Word search':
        'Ordjagt',
    'CRACK! Lightning strikes the truck and the piggy runs free.':
        'KRAK! Lynet slår ned i lastbilen, og grisen slipper fri.',
    'The piggy dives down a very deep rabbit hole.':
        'Grisen dykker ned i et meget dybt kaninhul.',
    'Hodlnaut the space cat gives him a lightning-bolt headlight.':
        'Rumkatten Hodlnaut giver ham en pandelampe formet som et lyn.',
    'Craig the rat sends him the wrong way, towards the killer ants.':
        'Rotten Craig sender ham den forkerte vej, mod dræbermyrerne.',
    'The white rabbit gives him a map to the Chamber of Answers.':
        'Den hvide kanin giver ham et kort til Svarenes Kammer.',
    'Torogoz leads him out to a new, free world.':
        'Torogoz fører ham ud til en ny, fri verden.',
    'Put the Story in Order':
        'Sæt historien i rækkefølge',
    'Story time':
        'Historietid',
    'Oh no, the story got mixed up! Write 1 to 6 in the boxes to put the pictures in the right order. Need help? Read the story at the start of the book.':
        'Åh nej, historien er blevet blandet sammen! Skriv 1 til 6 i felterne, så billederne kommer i den rigtige rækkefølge. Brug for hjælp? Læs historien forrest i bogen.',
    'small tree':
        'lille træ',
    'Spot the 7 Differences':
        'Find de 7 forskelle',
    'Look closely':
        'Kig godt efter',
    "These two pictures look the same... but they're not! Find 7 differences in the bottom picture and circle them.":
        'De to billeder ser ens ud... men det er de ikke! Find 7 forskelle i det nederste billede, og sæt ring om dem.',
    'Count & Find':
        'Tæl og find',
    'Counting':
        'Tælleleg',
    'Lightning Piggy dropped his things everywhere! Count each kind and write the number in the box.':
        'Lightning Piggy har tabt sine ting overalt! Tæl hver slags, og skriv tallet i feltet.',
    'Hero Sudoku':
        'Helte-sudoku',
    'Logic puzzle':
        'Logikopgave',
    'Every row, every column and every thick-lined box must have each hero exactly once. Draw the missing heroes, or just write their first letter.':
        'Hver række, hver kolonne og hver boks med tyk kant skal have hver helt præcis én gang. Tegn de manglende helte, eller skriv bare deres forbogstav.',
    'Warm-up: 4 x 4':
        'Opvarmning: 4 x 4',
    'Uses only Piggy, Hodlnaut, the White Rabbit and Satoshi.\n\nTip: look for a row or column that is missing just one hero!':
        'Bruger kun Piggy, Hodlnaut, Kaninen og Satoshi.\n\nTip: kig efter en række eller kolonne, hvor der kun mangler én helt!',
    'Challenge: 6 x 6':
        'Udfordring: 6 x 6',
    'Uses all six heroes. The thick boxes are 2 rows tall and 3 columns wide.':
        'Bruger alle seks helte. De tykke bokse er 2 rækker høje og 3 kolonner brede.',
    'Sats Maths: Count & Add':
        'Sats-matematik: Tæl og læg sammen',
    'Maths':
        'Matematik',
    'A sat is a tiny piece of a bitcoin. On this page, each coin is worth 1 sat.':
        'En sat er et bittelille stykke af en bitcoin. På denne side er hver mønt 1 sat værd.',
    '1. How many sats in each piggy bank?':
        '1. Hvor mange sats er der i hver sparegris?',
    '2. Story sums':
        '2. Regnehistorier',
    'Lightning Piggy has 5 sats. Hodlnaut gives him 3 more. How many sats does he have now?':
        'Lightning Piggy har 5 sats. Hodlnaut giver ham 3 mere. Hvor mange sats har han nu?',
    'The White Rabbit had 9 sats. She spent 4 sats on a carrot. How many sats are left?':
        'Den Hvide Kanin havde 9 sats. Hun brugte 4 sats på en gulerod. Hvor mange sats er der tilbage?',
    'Torogoz saves 2 sats every day. How many sats has she saved after 5 days?':
        'Torogoz sparer 2 sats hver dag. Hvor mange sats har hun sparet efter 5 dage?',
    'Lightning Dino found 10 sats and shared them equally with Lightning Lion. How many sats did each one get?':
        'Lightning Dino fandt 10 sats og delte dem ligeligt med Lightning Lion. Hvor mange sats fik de hver?',
    'Tidy your room':
        'Ryd op på værelset',
    'Feed the cat':
        'Giv katten mad',
    'Do your homework':
        'Lav lektier',
    'Wash the dishes':
        'Tag opvasken',
    'Sats Maths: Chores for Sats':
        'Sats-matematik: Pligter for sats',
    "Lots of families use Lightning Piggy to pay sats for helping at home. Here is the Lightning Piggy family's chore list:":
        'Mange familier bruger Lightning Piggy til at betale sats for at hjælpe derhjemme. Her er Lightning Piggy-familiens pligtliste:',
    'Chore':
        'Pligt',
    'Reward':
        'Belønning',
    'a) Lightning Piggy tidied his room and fed the cat. How many sats did he earn?':
        'a) Lightning Piggy ryddede op på værelset og gav katten mad. Hvor mange sats tjente han?',
    'b) Lightning Penguin did her homework 3 times this week. How many sats is that?':
        'b) Lightning Penguin lavede lektier 3 gange i denne uge. Hvor mange sats bliver det?',
    'c) Lightning Lion wants a book that costs 400 sats. He has 150 sats. How many more does he need?':
        'c) Lightning Lion vil have en bog, der koster 400 sats. Han har 150 sats. Hvor mange mangler han?',
    'd) The White Rabbit washed the dishes every day for a whole week. How many sats did she earn?':
        'd) Den Hvide Kanin tog opvasken hver dag i en hel uge. Hvor mange sats tjente hun?',
    'e) Which earns more: tidying your room 2 times, or feeding the cat 5 times? Explain!':
        'e) Hvad giver mest: at rydde op på værelset 2 gange eller at give katten mad 5 gange? Forklar!',
    'f) Hodlnaut earned 240 sats and saved half of them. How many sats did Hodlnaut save?':
        'f) Hodlnaut tjente 240 sats og sparede halvdelen. Hvor mange sats sparede Hodlnaut?',
    'Sats Maths: Big Numbers':
        'Sats-matematik: Store tal',
    "Bitcoin can be split into 100,000,000 tiny pieces called sats (short for satoshis, named after Bitcoin's mysterious creator, who used the nym Satoshi Nakamoto).":
        'En bitcoin kan deles i 100.000.000 bittesmå stykker, der hedder sats (kort for satoshis, opkaldt efter Bitcoins mystiske skaber, som brugte nymmet Satoshi Nakamoto).',
    '1 bitcoin = 100,000,000 sats':
        '1 bitcoin = 100.000.000 sats',
    'a) How many sats are in half a bitcoin (0.5 BTC)?':
        'a) Hvor mange sats er der i en halv bitcoin (0,5 BTC)?',
    'b) How many sats are in 0.001 BTC?':
        'b) Hvor mange sats er der i 0,001 BTC?',
    "c) Every hero's sign says 21,000 sats. If 10 heroes put their sats together, how many sats is that? How much is it in BTC?":
        'c) Alle heltenes skilte siger 21.000 sats. Hvis 10 helte lægger deres sats sammen, hvor mange sats er det så? Hvor meget er det i BTC?',
    'd) Lightning Llama saves 1,500 sats every week. How many weeks until she has 21,000 sats?':
        'd) Lightning Llama sparer 1.500 sats hver uge. Hvor mange uger går der, før hun har 21.000 sats?',
    'e) Lightning Piggy gets 2,500 sats of pocket money and saves 20% of it. How many sats does he save?':
        'e) Lightning Piggy får 2.500 sats i lommepenge og sparer 20 procent af dem. Hvor mange sats sparer han?',
    'f) Imagine sending sats costs 1 sat for every 1,000 sats you send. What would it cost to send 21,000 sats?':
        'f) Forestil dig, at det koster 1 sat for hver 1.000 sats, du sender. Hvad koster det at sende 21.000 sats?',
    'g) Only 21,000,000 bitcoin will ever exist. If they were shared equally between 8,000,000,000 people, how many sats would each person get?':
        'g) Der vil kun nogensinde findes 21.000.000 bitcoin. Hvis de blev delt ligeligt mellem 8.000.000.000 mennesker, hvor mange sats ville hver person så få?',
    "Satoshi's Secret Codes":
        'Satoshis hemmelige koder',
    'Code breaking':
        'Kodeknækkeri',
    'Satoshi the owl loves codes and puzzles. Crack the codes to read the secret messages!':
        'Uglen Satoshi elsker koder og gåder. Knæk koderne, og læs de hemmelige beskeder!',
    'Code 1: Number code':
        'Kode 1: Talkode',
    "Code 2: Satoshi's shift code":
        'Kode 2: Satoshis skiftekode',
    'Cypherpunks use secret codes (cryptography) to keep messages private. Bitcoin uses cryptography as a seal that proves who sent a payment (turn the page!). Here is an easy code: Satoshi moved every letter 3 steps forward in the alphabet (A became D, B became E...). To decode, find each code letter in the top row and write the letter underneath it.':
        'Cypherpunks bruger hemmelige koder (kryptografi) til at holde beskeder private. Bitcoin bruger kryptografi som et segl, der beviser, hvem der sendte en betaling (vend siden!). Her er en nem kode: Satoshi har flyttet hvert bogstav 3 pladser frem i alfabetet (A blev til D, B blev til E...). Find hvert kodebogstav i den øverste række, og skriv bogstavet nedenunder.',
    'code letter (top)  ->  real letter (bottom)':
        'kodebogstav (øverst)  ->  rigtigt bogstav (nederst)',
    'What do you think this message means? Talk about it with a grown-up!':
        'Hvad tror du, beskeden betyder? Snak om den med en voksen!',
    'Did you know? The very first bitcoin payment ever was sent by Satoshi Nakamoto to a cypherpunk called Hal Finney, in January 2009. Can you guess who Hal the panther is named after?':
        'Vidste du det? Den allerførste bitcoin-betaling blev sendt af Satoshi Nakamoto til en cypherpunk ved navn Hal Finney i januar 2009. Kan du gætte, hvem panteren Hal er opkaldt efter?',
    'Your nym':
        'Dit nym',
    'Your private key (nsec)':
        'Din private nøgle (nsec)',
    'Your home address':
        'Din hjemmeadresse',
    'Your favourite hero':
        'Din yndlingshelt',
    'Your password':
        'Din adgangskode',
    'Your npub (your public Nostr key)':
        'Din npub (din offentlige Nostr-nøgle)',
    "Your seed phrase (a wallet's 12 or 24 secret words)":
        'Din seed-frase (en tegnebogs 12 eller 24 hemmelige ord)',
    'A Lightning invoice QR code, so a friend can pay you':
        'En Lightning-faktura som QR-kode, så en ven kan betale dig',
    'Your real name and your school':
        'Dit rigtige navn og din skole',
    'A photo of your face':
        'Et billede af dit ansigt',
    'Cypherpunk Privacy Quest':
        'Cypherpunkens privatlivsmission',
    'Privacy':
        'Privatliv',
    'Cypherpunks write code to protect people\'s privacy and freedom, just like Satoshi and Hal in our story. In 1993 a cypherpunk called Eric Hughes wrote: "Privacy is the power to selectively reveal oneself to the world." That means YOU choose what to share, and who to share it with.':
        'Cypherpunks skriver kode, der beskytter folks privatliv og frihed, ligesom Satoshi og Hal i vores historie. I 1993 skrev en cypherpunk ved navn Eric Hughes, at privatliv er magten til selv at vælge, hvad man viser verden. Det betyder, at DU bestemmer, hvad du deler, og hvem du deler det med.',
    'What is a cypherpunk?':
        'Hvad er en cypherpunk?',
    'Online: share it or keep it secret?':
        'På nettet: del det eller hold det hemmeligt?',
    'Tick one box for each. When in doubt, keep it secret and ask a grown-up!':
        'Sæt ét kryds for hver. Er du i tvivl, så hold det hemmeligt og spørg en voksen!',
    'OK to share':
        'OK at dele',
    'Keep secret!':
        'Hemmeligt!',
    "Nostr is how people chat and post in the Lightning Piggy app. You don't need an email address or phone number: you get two keys instead. Your npub is like your letterbox: anyone can know it and send you notes. Your nsec is the key that opens it. Never share it with anyone! If you lose it, you cannot get your account back, so a grown-up should help you keep a backup somewhere safe.":
        'Nostr er der, hvor man chatter og skriver opslag i Lightning Piggy-appen. Du behøver ikke en e-mailadresse eller et telefonnummer: du får to nøgler i stedet. Din npub er som din postkasse: alle må kende den og sende dig beskeder. Din nsec er nøglen, der åbner den. Del den aldrig med nogen! Mister du den, kan du ikke få din konto tilbage, så en voksen bør hjælpe dig med at gemme en backup et sikkert sted.',
    'Your keys, explained':
        'Dine nøgler forklaret',
    'ESP32 board':
        'ESP32-board',
    "The tiny computer: the piggy's brain":
        'Den lille computer: grisens hjerne',
    'Screen':
        'Skærm',
    'Shows how many sats you have saved':
        'Viser, hvor mange sats du har sparet',
    'USB-C cable':
        'USB-C-kabel',
    'Gives the piggy power':
        'Giver grisen strøm',
    'Connects the piggy to the internet':
        'Forbinder grisen til internettet',
    'Wallet':
        'Tegnebog',
    'Where the sats really live (the piggy only watches it)':
        'Hvor dine sats i virkeligheden bor (grisen kigger bare på den)',
    'Case':
        'Kabinet',
    'Keeps the parts safe, and makes it look like a pig!':
        'Beskytter delene og får den til at ligne en gris!',
    'Lightning Address or QR code':
        'Lightning-adresse eller QR-kode',
    'Lets family and friends send you sats':
        'Lader familie og venner sende dig sats',
    "A friend scans your piggy's QR code":
        "En ven scanner din gris' QR-kode",
    'Sats zoom across the Lightning Network':
        'Sats suser hen over Lightning-netværket',
    'The sats land in your wallet':
        'Dine sats lander i din tegnebog',
    "Your piggy's screen shows the new total":
        "Din gris' skærm viser det nye beløb",
    'How a Lightning Piggy Works':
        'Sådan virker en Lightning Piggy',
    'Build workshop':
        'Byggeworkshop',
    'A Lightning Piggy is a tiny computer that watches a wallet and shows the sats inside. At a Group Build Workshop, builders put one together in about an hour!':
        'En Lightning Piggy er en lille computer, der holder øje med en tegnebog og viser de sats, der er i den. På en byggeworkshop samler deltagerne en på cirka en time!',
    '1. Match each part to its job':
        '1. Find hver dels opgave',
    'Draw a line from each part to the job it does.':
        'Tegn en streg fra hver del til den opgave, den har.',
    '2. Follow the sats!':
        '2. Følg dine sats!',
    'Number the boxes 1 to 4 to show how sats travel to your piggy.':
        'Nummerér felterne 1 til 4, så de viser, hvordan sats rejser hen til din gris.',
    'Lightning Piggy is open source: anyone can read its code, build one and help make it better. Ask a grown-up if there is a build workshop or maker space near you!':
        'Lightning Piggy er open source: alle kan læse koden, bygge en og hjælpe med at gøre den bedre. Spørg en voksen, om der er en byggeworkshop eller et makerspace i nærheden!',
    'Piggy Build Challenge':
        'Piggy-byggeudfordringen',
    'Design & build':
        'Design og byg',
    'Design a piggy bank case for a Lightning Piggy device. You can build it from cardboard, clay or recycled things. Plan it here first!':
        'Design et sparegrise-kabinet til en Lightning Piggy. Du kan bygge det af pap, ler eller genbrugsting. Planlæg det her først!',
    'Front view':
        'Set forfra',
    'Side view':
        'Set fra siden',
    'My case is called:':
        'Mit kabinet hedder:',
    'My materials':
        'Mine materialer',
    'Cardboard':
        'Pap',
    'Clay':
        'Ler',
    'Recycled boxes or bottles':
        'Genbrugsæsker eller -flasker',
    'Tape and glue':
        'Tape og lim',
    'Paint':
        'Maling',
    'Something else: ____________':
        'Noget andet: ____________',
    'Designer checklist':
        'Designerens tjekliste',
    'A window, so you can see the screen':
        'Et vindue, så man kan se skærmen',
    'A hole for the USB-C cable':
        'Et hul til USB-C-kablet',
    'A way to open it, to fix things':
        'En måde at åbne det på, så man kan reparere',
    'Strong enough to carry':
        'Stærkt nok til at blive båret',
    'A lightning bolt somewhere!':
        'Et lyn et eller andet sted!',
    'It looks like a hero':
        'Det ligner en helt',
    'Ask a grown-up to help with scissors and glue. If you share a photo of your build online, show the piggy, not your face or your home!':
        'Få en voksen til at hjælpe med saks og lim. Deler du et billede af dit byggeri på nettet, så vis grisen, ikke dit ansigt eller dit hjem!',
    'Piggy Pips: Randomness Lab':
        'Piggy Pips: Tilfældighedslab',
    'Bitcoin keys':
        'Bitcoin-nøgler',
    "A Bitcoin key starts with a secret number that nobody can guess. At the Piggy Pips workshop, smart savers make one by drawing words from a bowl. Let's try with a coin!":
        'En Bitcoin-nøgle starter med et hemmeligt tal, som ingen kan gætte. På Piggy Pips-workshoppen laver kloge sparere et ved at trække ord fra en skål. Lad os prøve med en mønt!',
    '1. Flip a coin 24 times':
        '1. Slå plat og krone 24 gange',
    'Write H for heads or T for tails. Never pick the side you like: let the coin decide!':
        'Skriv K for krone eller P for plat. Vælg aldrig den side, du bedst kan lide: lad mønten bestemme!',
    'Heads:':
        'Krone:',
    'Tails:':
        'Plat:',
    'Did you get exactly 12 each? Why not?':
        'Fik du præcis 12 af hver? Hvorfor ikke?',
    '2. Make a practice secret':
        '2. Lav en øvehemmelighed',
    'Flip 4 times for each word. Heads scores the number above the box; tails scores 0. Add up your score and find your word in the list.':
        'Slå 4 gange for hvert ord. Krone giver tallet over feltet; plat giver 0. Læg dine point sammen, og find dit ord på listen.',
    'PRACTICE ONLY! This is a game. Never use words from this book, or words made while other people are watching, for a real wallet. A real Bitcoin seed is made alone, with a trusted grown-up, and is never typed into a phone, a computer or a website.':
        'KUN TIL ØVELSE! Det her er en leg. Brug aldrig ord fra denne bog, eller ord lavet mens andre kigger på, til en rigtig tegnebog. En rigtig Bitcoin-seed laves alene, sammen med en voksen, du stoler på, og skrives aldrig ind på en telefon, en computer eller en hjemmeside.',
    '3. Mind-blowing maths':
        '3. Vild matematik',
    'a) With 16 words, how many different 2-word secrets can you make? (16 x 16)':
        'a) Med 16 ord, hvor mange forskellige hemmeligheder på 2 ord kan du lave? (16 x 16)',
    'b) How many different 3-word secrets?':
        'b) Hvor mange forskellige hemmeligheder på 3 ord?',
    'c) Each real Bitcoin word is like 11 coin flips. How many flips for 11 words?':
        'c) Hvert rigtigt Bitcoin-ord svarer til 11 møntkast. Hvor mange kast er 11 ord?',
    "Bitcoin's Magic Numbers":
        'Bitcoins magiske tal',
    'Bitcoin runs on a few clever numbers that never change. Nobody is in charge of them: not a king, not a bank, not a president. Work them out!':
        'Bitcoin kører på nogle få smarte tal, som aldrig ændrer sig. Ingen bestemmer over dem: ikke en konge, ikke en bank, ikke en præsident. Regn dem ud!',
    "1. Bitcoin's heartbeat":
        '1. Bitcoins hjerteslag',
    'All over the world, a new block of Bitcoin payments is added about every 10 minutes, day and night.':
        'Over hele verden kommer der en ny blok Bitcoin-betalinger ca. hvert 10. minut.',
    'a) How many blocks in one hour?':
        'a) Hvor mange blokke på én time?',
    'b) How many blocks in one day? (24 hours)':
        'b) Hvor mange blokke på ét døgn? (24 timer)',
    'c) How many blocks in two weeks? (14 days)':
        'c) Hvor mange blokke på to uger? (14 dage)',
    "Your answer to c) is special: every two weeks, Bitcoin checks itself and makes its puzzle harder or easier, to keep the heartbeat steady. A thermostat with nobody's hand on the dial!":
        'Dit svar på c) er specielt: hver anden uge tjekker Bitcoin sig selv og gør sin opgave sværere eller lettere, så hjerteslaget holder takten.',
    '2. The halving staircase':
        '2. Halveringstrappen',
    'Miners who add a block earn new bitcoin. Every 210,000 blocks (about 4 years) that reward is cut in half. Fill in the steps!':
        'Minere, der tilføjer en blok, tjener nye bitcoin. For hver 210.000 blokke (cirka 4 år) bliver belønningen halveret. Udfyld trinene!',
    '3. Where does 21 million come from?':
        '3. Hvor kommer 21 millioner fra?',
    'Add up the staircase forever (50 + 25 + 12.5 + ...) and you get closer and closer to 100, but never past it. Each era has 210,000 blocks.':
        'Læg trappen sammen for evigt (50 + 25 + 12,5 + ...), og du kommer tættere og tættere på 100, men aldrig forbi. Hver æra har 210.000 blokke.',
    'bitcoin, and not one more!':
        'bitcoin, og ikke én mere!',
    '4. The shrinking treasure':
        '4. Den skrumpende skat',
    'In era 1, miners dug up 10,500,000 bitcoin. Each era digs up half as much as the one before.':
        'I æra 1 gravede minerne 10.500.000 bitcoin frem. Hver æra giver halvt så meget.',
    'a) Era 2:':
        'a) Æra 2:',
    'b) Era 3:':
        'b) Æra 3:',
    'Did you know? A well-shuffled pack of cards is almost certainly in an order that has never existed before! Huge random numbers keep Bitcoin keys safe.':
        'Vidste du det? Et godt blandet spil kort ligger i en helt ny rækkefølge!',
    'Piglet Treasure Map':
        'Piglet-skattekort',
    'Map reading':
        'Kortlæsning',
    'In real life, Piglets are hidden treasure tags you can hunt for with the Lightning Piggy app. Some even hold real sats! Use the letters across the top and the numbers down the side to find each square. (C2 means column C, row 2.)':
        'I virkeligheden er Piglets skjulte skattemærker, du kan gå på jagt efter med Lightning Piggy-appen. Nogle indeholder endda rigtige sats! Brug bogstaverne foroven og tallene i siden til at finde hvert felt. (C2 betyder kolonne C, række 2.)',
    '1. Draw a little piglet in each of these squares: C2, F4, A5 and E7.':
        '1. Tegn en lille gris i hvert af disse felter: C2, F4, A5 og E7.',
    '2. Which square is the rabbit hole in?':
        '2. Hvilket felt er kaninhullet i?',
    '3. Who is waiting for you in square G2?':
        '3. Hvem venter på dig i felt G2?',
    '4. Start at the rabbit hole. Go 2 squares up and 1 square left. Who do you meet?':
        '4. Start ved kaninhullet. Gå 2 felter op og 1 felt til venstre. Hvem møder du?',
    '5. How many trees can you count on the map?':
        '5. Hvor mange træer kan du tælle på kortet?',
    '6. Which square is the treasure chest in?':
        '6. Hvilket felt er skattekisten i?',
    'Treasure hunting in real life? Always go with a grown-up, stay safe near roads and water, and never post where you live.':
        'Skattejagt i virkeligheden? Tag altid en voksen med, pas på ved veje og vand, og del aldrig, hvor du bor.',
    'Lightning Crossword':
        'Lightning-krydsord',
    'Crossword':
        'Krydsord',
    'Use the clues to fill in the grid. Most of the answers are in the origin story!':
        'Brug ledetrådene til at udfylde krydsordet. De fleste svar står i historien!',
    'Across':
        'Vandret',
    'Down':
        'Lodret',
    'How many sats are in 1 bitcoin?':
        'Hvor mange sats er der i 1 bitcoin?',
    'How many bitcoin will there ever be?':
        'Hvor mange bitcoin vil der nogensinde være?',
    '21 million':
        '21 millioner',
    'As many as people want':
        'Så mange, som folk vil have',
    '1 billion':
        '1 milliard',
    'Who created Bitcoin?':
        'Hvem skabte Bitcoin?',
    'Someone using the nym Satoshi Nakamoto':
        'En person, der brugte nymmet Satoshi Nakamoto',
    'A big bank':
        'En stor bank',
    'Schifty the monkey':
        'Aben Schifty',
    'Where are the bitcoin of a Lightning Piggy really kept?':
        'Hvor er en Lightning Piggys bitcoin i virkeligheden?',
    "Inside the piggy's tummy":
        'Inde i grisens mave',
    'In the wallet it is connected to':
        'I den tegnebog, den er forbundet til',
    'Under the bed':
        'Under sengen',
    '"Not your keys, not your coins" means...':
        '"Ikke dine nøgler, ikke dine mønter" betyder...',
    'If someone else holds your keys, they really control your coins':
        'Hvis en anden har dine nøgler, er det i virkeligheden dem, der styrer dine mønter',
    'Keys are made of coins':
        'Nøgler er lavet af mønter',
    'Never lose your house keys':
        'Mist aldrig dine husnøgler',
    'What is a nym?':
        'Hvad er et nym?',
    "A made-up name you use online, so you don't have to share your real name":
        'Et opdigtet navn, du bruger på nettet, så du ikke behøver at dele dit rigtige navn',
    'A kind of sandwich':
        'En slags sandwich',
    'Who should you share your private key (nsec) or seed phrase with?':
        'Hvem må du dele din private nøgle (nsec) eller seed-frase med?',
    'Nobody, not even your best friend':
        'Ingen, ikke engang din bedste ven',
    'Your best friend':
        'Din bedste ven',
    'Anyone who asks nicely':
        'Alle, der spørger pænt',
    'On Nostr, who is in charge of your account?':
        'Hvem bestemmer over din konto på Nostr?',
    'You are, because you hold the keys':
        'Det gør du, fordi du har nøglerne',
    'The company that made the app':
        'Firmaet, der lavede appen',
    'Whoever has the most followers':
        'Den med flest følgere',
    'Lightning Piggy is "open source". That means...':
        'Lightning Piggy er "open source". Det betyder...',
    'Anyone can see, learn from and improve its code':
        'Alle kan se, lære af og forbedre koden',
    'Its lid is always open':
        'Låget står altid åbent',
    "It's only open on Sundays":
        'Den har kun åbent om søndagen',
    'Smart Saver Quiz':
        'Klog Sparer-quiz',
    'Quiz':
        'Quiz',
    'Tick the right answer. Some of these were in the book... and some you might need to ask a grown-up about!':
        'Sæt kryds ved det rigtige svar. Nogle af svarene står i bogen... og nogle må du måske spørge en voksen om!',
    'Invent Your Own Lightning Hero':
        'Opfind din egen Lightning-helt',
    'Character Design Challenge':
        'Karakterdesign-udfordringen',
    'Lightning Piggy escaped down a rabbit hole and found freedom. Invent a new hero for his story! Give it a lightning bolt, big friendly eyes and a sign that shows its sats.':
        'Lightning Piggy flygtede ned i et kaninhul og fandt friheden. Opfind en ny helt til hans historie! Giv den et lyn, store venlige øjne og et skilt, der viser dens sats.',
    'Draw your hero holding this sign!':
        'Tegn din helt, mens den holder skiltet!',
    "My hero's nym:":
        'Min helts nym:',
    'What animal is it?':
        'Hvilket dyr er det?',
    'Its superpower:':
        'Dens superkraft:',
    'What is it saving sats for?':
        'Hvad sparer den sats op til?',
    'Design a Wallet Card':
        'Design et tegnebogskort',
    'Design':
        'Design',
    "In the Lightning Piggy phone app, every wallet gets its own card design, like the Bee, the Whale and the Wise Owl. Now it's your turn to be the designer!":
        'I Lightning Piggy-appen får hver tegnebog sit eget kortdesign, fx Bien, Hvalen og Den Kloge Ugle. Nu er det din tur til at være designer!',
    'My Wallet':
        'Min tegnebog',
    '21,000 sats':
        '21.000 sats',
    'Designer rules: put your character on the RIGHT, so the balance on the left is easy to read. Use bold black outlines, big eyes and lots of colourful paint splatters!':
        'Designerregler: sæt din figur til HØJRE, så beløbet til venstre er let at læse. Brug tykke sorte konturer, store øjne og masser af farverige malingsklatter!',
    'Card name: ____________':
        'Kortets navn: ____________',
    'My Sats Savings Tracker':
        'Min sats-sparetracker',
    'Saving':
        'Opsparing',
    'Saving is a superpower! Pick a goal, then colour in one coin each time you save.':
        'At spare op er en superkraft! Vælg et mål, og farvelæg én mønt, hver gang du sparer.',
    "I'm saving for:":
        'Jeg sparer op til:',
    'Each coin =':
        'Hver mønt =',
    'My goal:':
        'Mit mål:',
    'Every coin brings you closer to your goal!':
        'Hver mønt bringer dig tættere på dit mål!',
    'My chore chart':
        'Mit pligtskema',
    'Mon':
        'Man',
    'Tue':
        'Tir',
    'Wed':
        'Ons',
    'Thu':
        'Tor',
    'Fri':
        'Fre',
    'Sat':
        'Lør',
    'Sun':
        'Søn',
    'Chore (and sats)':
        'Pligt (og sats)',
    'Smart Saver':
        'Klog Sparer',
    'Certificate':
        'Diplom',
    'This certificate is proudly awarded to the Lightning Hero known as':
        'Dette diplom gives med stolthed til Lightning-helten kendt som',
    '(write your nym here, not your real name)':
        '(skriv dit nym her, ikke dit rigtige navn)',
    'for finishing the Lightning Piggy Colour, Puzzle & Learn Book. You are now an official Lightning Hero: a smart saver who knows that every sat counts!':
        'for at have gennemført Lightning Piggy-bogen Farvelæg, løs & lær. Du er nu en officiel Lightning-helt: en klog sparer, der ved, at hver eneste sat tæller!',
    'Date (or block height!)':
        'Dato (eller blokhøjde!)',
    'Signed with your nym':
        'Underskrevet med dit nym',
    '1) Piggy 3, Penguin 6, Lion 8.  2) 5 + 3 = 8 sats; 9 - 4 = 5 sats; 2 x 5 = 10 sats; 10 / 2 = 5 sats each.':
        '1) Piggy 3, Penguin 6, Lion 8.  2) 5 + 3 = 8 sats; 9 - 4 = 5 sats; 2 x 5 = 10 sats; 10 / 2 = 5 sats hver.',
    'a) 50 + 20 = 70 sats  b) 3 x 100 = 300 sats  c) 400 - 150 = 250 sats  d) 7 x 30 = 210 sats  e) Neither! Both earn 100 sats (2 x 50 = 5 x 20).  f) 240 / 2 = 120 sats':
        'a) 50 + 20 = 70 sats  b) 3 x 100 = 300 sats  c) 400 - 150 = 250 sats  d) 7 x 30 = 210 sats  e) Ingen af dem! Begge giver 100 sats (2 x 50 = 5 x 20).  f) 240 / 2 = 120 sats',
    'a) 50,000,000 sats  b) 100,000 sats  c) 210,000 sats = 0.0021 BTC  d) 14 weeks  e) 500 sats  f) 21 sats  g) 21,000,000 x 100,000,000 / 8,000,000,000 = 262,500 sats each':
        'a) 50.000.000 sats  b) 100.000 sats  c) 210.000 sats = 0,0021 BTC  d) 14 uger  e) 500 sats  f) 21 sats  g) 21.000.000 x 100.000.000 / 8.000.000.000 = 262.500 sats hver',
    '1) See the map.  2) E5  3) Satoshi  4) Hodlnaut (E5 -> E3 -> D3)  ':
        '1) Se kortet.  2) E5  3) Satoshi  4) Hodlnaut (E5 -> E3 -> D3)  ',
    'Top-left to bottom-right: ':
        'Fra øverst til venstre til nederst til højre: ',
    'Piggy -> 3rd shadow, Hodlnaut -> 5th, Torogoz -> 4th, Satoshi -> 2nd, White Rabbit -> 1st.':
        'Piggy -> 3. skygge, Hodlnaut -> 5., Torogoz -> 4., Satoshi -> 2., Den Hvide Kanin -> 1.',
    'The sun is orange; a cloud is missing; the small tree by the rabbit is gone; a coin is missing; there is an extra lightning bolt; the big tree is pink; the pink flower is gone.':
        'Solen er orange; en sky mangler; det lille træ ved kaninen er væk; en mønt mangler; der er et ekstra lyn; det store træ er lyserødt; den lyserøde blomst er væk.',
    'OK to share: ':
        'OK at dele: ',
    '.  Keep secret: ':
        '.  Hemmeligt: ',
    ' (left to right).':
        ' (fra venstre mod højre).',
    'Craig the rat: he sent the piggy the wrong way, towards the killer ants.':
        'Rotten Craig: han sendte grisen den forkerte vej, mod dræbermyrerne.',
    'Answers (part 1)':
        'Svar (del 1)',
    "No peeking... unless you're done!":
        'Ingen kigning... medmindre du er færdig!',
    'Maze: ':
        'Labyrint: ',
    'the rabbit hole':
        'kaninhullet',
    'the deep tunnels':
        'de dybe tunneler',
    'Word search: ':
        'Ordjagt: ',
    "Who's the trickster?":
        'Hvem er snydepelsen?',
    'Answers (part 2)':
        'Svar (del 2)',
    'Great work, Lightning hero!':
        'Flot arbejde, Lightning-helt!',
    'Answers (part 3)':
        'Svar (del 3)',
    'You did it!':
        'Du klarede det!',
    'Lightning Piggy: Colour, Puzzle & Learn Book':
        'Lightning Piggy: Farvelæg, løs & lær',
    'Made with the Lightning Piggy heroes':
        'Lavet med Lightning Piggy-heltene',
    'A colouring and activity book for smart savers aged 6-14':
        'En male- og aktivitetsbog for kloge sparere på 6-14 år',
    'Colour Lightning Piggy!':
        'Farvelæg Lightning Piggy!',
    'Lightning Piggy is a Bitcoin piggy bank. His screen shows how many sats you have saved!':
        'Lightning Piggy er en Bitcoin-sparegris. Hans skærm viser, hvor mange sats du har sparet!',
    'Colour Hodlnaut!':
        'Farvelæg Hodlnaut!',
    'Hodlnaut the space cat floats deep in the rabbit hole and gave Piggy a lightning-bolt headlight to find the way.':
        'Rumkatten Hodlnaut svæver dybt nede i kaninhullet og gav Piggy en pandelampe formet som et lyn, så han kunne finde vej.',
    'Down the Rabbit Hole':
        'Ned i kaninhullet',
    'Help Lightning Piggy find his way through the rabbit hole to the Chamber of Answers.':
        'Hjælp Lightning Piggy med at finde vej gennem kaninhullet til Svarenes Kammer.',
    'Colour Schifty!':
        'Farvelæg Schifty!',
    'Schifty the golden monkey wanted to swap Piggy\'s light for a lump of rock. Piggy politely said: "No, thank you!"':
        'Den gyldne abe Schifty ville bytte Piggys lys for en klump sten. Piggy sagde høfligt: "Nej tak!"',
    'Colour the White Rabbit!':
        'Farvelæg Den Hvide Kanin!',
    'The orange-eyed white rabbit knows every tunnel of the rabbit hole. She gave Piggy a map!':
        'Den hvide kanin med de orange øjne kender alle tunneler i kaninhullet. Hun gav Piggy et kort!',
    'Word Search: Easy':
        'Ordjagt: Let',
    'Find the 10 words. They go across (left to right) or down (top to bottom). Tick each word when you find it!':
        'Find de 10 ord. De står vandret (fra venstre mod højre) eller lodret (oppefra og ned). Sæt kryds ved hvert ord, når du finder det!',
    'Colour Satoshi!':
        'Farvelæg Satoshi!',
    "Satoshi the wise owl writes code in the Chamber of Answers. Bitcoin's creator used the nym Satoshi Nakamoto, and to this day nobody knows who they really are!":
        'Uglen Satoshi skriver kode i Svarenes Kammer. Bitcoins skaber brugte nymmet Satoshi Nakamoto, og den dag i dag ved ingen, hvem det i virkeligheden er!',
    'Colour Hal!':
        'Farvelæg Hal!',
    'Hal the panther is a cypherpunk: someone who writes code to keep people private and free.':
        'Panteren Hal er en cypherpunk: en, der skriver kode for at holde folk private og frie.',
    'The Deep, Deep Tunnels':
        'De dybe, dybe tunneler',
    'The rabbit hole goes very deep indeed! Can you find the only path to the Chamber of Answers?':
        'Kaninhullet er meget, meget dybt! Kan du finde den eneste vej til Svarenes Kammer?',
    'Colour Torogoz!':
        'Farvelæg Torogoz!',
    "Torogoz is a real bird too! It's the national bird of El Salvador, and it led Piggy out to a new, free world.":
        'Torogoz findes også i virkeligheden! Det er El Salvadors nationalfugl, og den førte Piggy ud til en ny, fri verden.',
    'Colour Lightning Penguin!':
        'Farvelæg Lightning Penguin!',
    'Lightning Penguin was one of the very first heroes you could choose to show on a Lightning Piggy screen.':
        'Lightning Penguin var en af de allerførste helte, man kunne vælge at vise på skærmen på en Lightning Piggy.',
    'Colour Lightning Dino!':
        'Farvelæg Lightning Dino!',
    'Secret tip: tap the little lightning bolt on a Lightning Piggy screen 3 times fast, and a hidden jumping game appears!':
        'Hemmeligt tip: tryk hurtigt 3 gange på det lille lyn på en Lightning Piggy-skærm, så dukker et skjult hoppespil op!',
    'Colour Lightning Lion!':
        'Farvelæg Lightning Lion!',
    'Lightning Lion is brave! It takes courage to save your sats instead of spending them straight away.':
        'Lightning Lion er modig! Det kræver mod at spare sine sats i stedet for at bruge dem med det samme.',
    'Colour Lightning Llama!':
        'Farvelæg Lightning Llama!',
    'Lightning Llama is calm and patient. Saving a little bit every week really adds up!':
        'Lightning Llama er rolig og tålmodig. At spare lidt op hver uge bliver til meget!',
    'Word Search: Brain-Buster':
        'Ordjagt: Hjernevrider',
    'Find the 15 words. They can go across, down, diagonally... and even backwards!':
        'Find de 15 ord. De kan stå vandret, lodret, på skrå... og endda baglæns!',
    'Colour Lightning Honey Badger!':
        'Farvelæg Lightning Honey Badger!',
    'Honey badgers are famous for never giving up. Bitcoiners love them!':
        'Honninggrævlinger er kendt for aldrig at give op. Bitcoinere elsker dem!',
    'Colour the Lightning Family!':
        'Farvelæg Lightning-familien!',
    'Cluck! The chicken is a hero of the Lightning Family.':
        'Kluk! Hønen er en helt i Lightning-familien.',
    'A loyal friend who always guards the piggy bank.':
        'En trofast ven, der altid vogter sparegrisen.',
    "Squirrels save nuts for winter. That's saving!":
        'Egern sparer nødder til vinteren. Det er at spare op!',
    'McPiggy is Lightning Piggy in his work cap.':
        'McPiggy er Lightning Piggy med arbejdskasket på.',
    'Colour the Friends!':
        'Farvelæg vennerne!',
    'Kiki is a friend from Ubel Owl Studios.':
        'Kiki er en ven fra Ubel Owl Studios.',
    "Rufus is Kiki's pal from Ubel Owl Studios.":
        'Rufus er Kikis kammerat fra Ubel Owl Studios.',
    'Toby is ready for an adventure!':
        'Toby er klar til eventyr!',
    'Ubel Owl gives the studio its name.':
        'Ubel Owl har givet studiet sit navn.',
    'Colour Lightning Piggy Love!':
        'Farvelæg Lightning Piggy Love!',
    'Thank you for colouring, puzzling and learning with the Lightning heroes. We love you!':
        'Tak, fordi du farvelagde, løste opgaver og lærte sammen med Lightning-heltene. Vi elsker dig!',
    'Lightning Piggy - Colour, Puzzle & Learn Book.pdf':
        'Lightning Piggy - Farvelæg, løs og lær (dansk).pdf',
    'level':
        'niveau',
    'blocks':
        'blokke',
    '21,000':
        '21.000',
    'FINISH':
        'MÅL',
    '1,000,000':
        '1.000.000',
    '100,000,000':
        '100.000.000',
    '100  x  210,000  =':
        '100  x  210.000  =',
}


def dk(n):
    """Danish number format: 21000 -> '21.000'."""
    return f"{n:,}".replace(",", ".")


SRC = [
    ('labels = ["bolts", "coins", "keys", "piggies", "stars"]', 'labels = ["lyn", "mønter", "nøgler", "grise", "stjerner"]'),
    ('("easy" if name == "easy" else "tricky")', '("let" if name == "easy" else "hjernevrider")'),
    # helpers available to the generated book
    ("def shift(s, k):", "from lang_da import dk\n\n\ndef shift(s, k):"),
    # puzzle words
    ('SUD_LETTERS = {"piggy": "P", "hodlnaut": "H", "rabbit": "R",',
     'SUD_LETTERS = {"piggy": "P", "hodlnaut": "H", "rabbit": "K",'),
    ('MSG1 = "SAVE YOUR SATS"', 'MSG1 = "SPAR DINE SATS"'),
    ('MSG2 = "NOT YOUR KEYS, NOT YOUR COINS"', 'MSG2 = "STOL IKKE, TJEK SELV"'),
    ('''PIP_WORDS = ["PIGGY", "BOLT", "COIN", "OWL", "MOON", "ZAP", "ACORN", "STORM",
             "HOLE", "MAP", "CAT", "RABBIT", "TREE", "KEY", "STAR", "NUT"]''',
     '''PIP_WORDS = ["GRIS", "LYN", "MØNT", "UGLE", "MÅNE", "ZAP", "AGERN", "STORM",
             "HUL", "KORT", "KAT", "KANIN", "TRÆ", "NØGLE", "SOL", "NØD"]'''),
    ('["PIGGY", "SATS", "SAVE", "OWL", "RABBIT", "BOLT", "ZAP", "COIN", "NYM", "MAP"]',
     '["GRIS", "SATS", "SPAR", "UGLE", "KANIN", "LYN", "ZAP", "KAT", "NYM", "KORT"]'),
    ('''["LIGHTNING", "BITCOIN", "HODLNAUT", "SATOSHI", "TOROGOZ", "SCHIFTY", "PANTHER",
                                "WALLET", "NOSTR", "PIGLET", "SAVINGS", "KEYS", "PRIVACY", "FREEDOM", "TREASURE"]''',
     '''["LYNET", "BITCOIN", "HODLNAUT", "SATOSHI", "TOROGOZ", "SCHIFTY", "PANTER",
                                "TEGNEBOG", "NOSTR", "PIGLET", "OPSPARING", "KANINHUL", "PRIVATLIV", "FRIHED", "SKATTEJAGT"]'''),
    # crossword: Danish words and clues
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
    "PIGGY": "Vores lyserøde helt, der sparer op",
    "SATOSHI": "Den kloge ugle i Svarenes Kammer",
    "HAL": "Panteren, der koder med Satoshi",
    "TOROGOZ": "Sangfuglen, der fører Piggy ud",
    "HODLNAUT": "Rumkat med en lyn-pandelampe",
    "KANIN": "Hvid, med orange øjne",
    "KORT": "Det giver kaninen Piggy",
    "SATS": "Bittesmå stykker af en bitcoin",
    "LYNET": "Det slog ned i lastbilen",
    "TEGNEBOG": "Her opbevares dine bitcoin",
    "SCHIFTY": "Gylden abe, der ville bytte",
    "MYRER": "Craig sendte Piggy mod dræber...",
    "KODE": "Det skriver Satoshi og Hal",
    "NYM": "Opdigtet navn til nettet",
}'''),
    # f-strings
    ('f"Word {r + 1}:"', 'f"Ord {r + 1}:"'),
    ('f"Era {i + 1}"', 'f"Æra {i + 1}"'),
    ('f"Join all {page_dots.n} dots to reveal Lightning Piggy!"',
     'f"Forbind alle {page_dots.n} prikker, og find Lightning Piggy!"'),
    ('''a["count"] = ", ".join(f"{v} {k if k != 'piggy' else 'piggie'}s" for k, v in COUNTS.items())''',
     '''a["count"] = ", ".join(f"{v} {DA_COUNT[k]}" for k, v in COUNTS.items())'''),
    ('''    a["codes"] = f"Code 1: {MSG1}.  Code 2: {MSG2}. It means: if someone else holds the keys to your " \\
                 f"bitcoin, they control it. Holding your own keys keeps your coins truly yours."''',
     '''    a["codes"] = (f"Kode 1: {MSG1}.  Kode 2: {MSG2}. Det betyder: stol ikke bare på andre, men tjek "
                  f"selv efter. Bitcoinere kalder det \\"Don't trust, verify\\".")'''),
    ('f"5) {len(MAP_TREES)} trees  6) H8")', 'f"5) {len(MAP_TREES)} træer  6) H8")'),
    ('''    a["pips"] = (f"1) Any answer is right! Random flips are rarely exactly half and half.  "
                 f"3) a) {16 * 16} b) {16 ** 3:,} c) {11 * 11} flips")''',
     '''    a["pips"] = (f"1) Alle svar er rigtige! Tilfældige kast giver sjældent præcis halvt af hver.  "
                 f"3) a) {16 * 16} b) {dk(16 ** 3)} c) {11 * 11} kast")'''),
    ('''    a["magic"] = (f"1) a) {60 // 10} b) {6 * 24} c) {6 * 24 * 14:,} blocks  2) 50, 25, 12.5, 6.25, 3.125  "
                  f"3) {100 * 210_000:,}  4) a) {10_500_000 // 2:,} b) {10_500_000 // 4:,} bitcoin")''',
     '''    a["magic"] = (f"1) a) {60 // 10} b) {6 * 24} c) {dk(6 * 24 * 14)} blokke  2) 50; 25; 12,5; 6,25; 3,125  "
                  f"3) {dk(100 * 210_000)}  4) a) {dk(10_500_000 // 2)} b) {dk(10_500_000 // 4)} bitcoin")'''),
    ('    a = {}\n', '    a = {}\n    DA_COUNT = {"bolt": "lyn", "coin": "mønter", "key": "nøgler", "piggy": "grise", "star": "stjerner"}\n'),
]


# ---------- the newer pages (trading chain, now or later, good money, seal, scam, block race, build a block, guide)
TR.update({'For Grown-ups & Teachers': 'Til voksne og lærere',
 'A note before you start': 'Inden I går i gang',
 "Lightning Piggy's Colour, Puzzle & Learn Book mixes colouring, puzzles and gentle learning about money and Bitcoin for smart savers aged 6-14. The heroes explain saving, trading, secret codes and how Bitcoin works through stories and games. Every page stands on its own: smart savers can start anywhere, alone or with a grown-up. The book explains how things work: it does not tell anyone what to think about money.": 'Lightning Piggys Farvelæg, løs & lær blander farvelægning, opgaver og blid læring om penge og Bitcoin for kloge sparere på 6-14 år. Heltene forklarer opsparing, byttehandel, hemmelige koder og hvordan Bitcoin virker, gennem historier og lege. Hver side kan bruges for sig: man kan starte hvor som helst, alene eller sammen med en voksen. Bogen forklarer, hvordan tingene virker: den fortæller ingen, hvad de skal mene om penge.',
 'No money, no accounts, no devices needed.': 'Ingen penge, ingen konti, ingen skærme.',
 'Pencils, crayons and some dice are all you need. Nothing asks for a name or personal details: the heroes use a nym.': 'Blyanter, farver og nogle terninger er alt, der skal til. Ingen side beder om navn eller personlige oplysninger: heltene bruger et nym.',
 'What each part teaches': 'Hvad man lærer i hver del',
 'Pages': 'Sider',
 'What smart savers learn': 'Det lærer de kloge sparere',
 'Age · time': 'Alder · tid',
 'The story and colouring pages': 'Historien og malesiderne',
 'Meet the heroes, read together, relax and colour. A calm start for every age.': 'Mød heltene, læs sammen, slap af og '
                                                                                  'farvelæg. En rolig start for alle '
                                                                                  'aldre.',
 'Dot-to-dot, matching, counting, mazes, word searches, sudoku, crossword, spot the difference, treasure map': 'Prik-til-prik, '
                                                                                                               'matching, '
                                                                                                               'tælling, '
                                                                                                               'labyrinter, '
                                                                                                               'ordjagter, '
                                                                                                               'sudoku, '
                                                                                                               'krydsord, '
                                                                                                               'find '
                                                                                                               'forskellene, '
                                                                                                               'skattekort',
 'Focus, counting, patience, logic, spelling and map reading.': 'Koncentration, tælling, tålmodighed, logik, stavning '
                                                                'og kortlæsning.',
 'Counting and adding with sats, earning sats by helping at home, and big numbers: 1 bitcoin = 100,000,000 sats.': 'At '
                                                                                                                   'tælle '
                                                                                                                   'og '
                                                                                                                   'lægge '
                                                                                                                   'sammen '
                                                                                                                   'med '
                                                                                                                   'sats, '
                                                                                                                   'tjene '
                                                                                                                   'sats '
                                                                                                                   'ved '
                                                                                                                   'at '
                                                                                                                   'hjælpe '
                                                                                                                   'derhjemme, '
                                                                                                                   'og '
                                                                                                                   'store '
                                                                                                                   'tal: '
                                                                                                                   '1 '
                                                                                                                   'bitcoin '
                                                                                                                   '= '
                                                                                                                   '100.000.000 '
                                                                                                                   'sats.',
 'Swap Shop: The Trading Chain': 'Byttebutikken: Byttekæden',
 'Swapping things is tricky when nobody wants what you have. Money makes trading easy.': 'Det er svært at bytte, når '
                                                                                         'ingen vil have det, du har. '
                                                                                         'Penge gør handel nemt.',
 'Now or Later?': 'Nu eller senere?',
 'Patience and saving goals: sometimes waiting gets you something bigger.': 'Tålmodighed og sparemål: nogle gange får '
                                                                            'man noget større ved at vente.',
 'What Makes Good Money?': 'Hvad er gode penge?',
 'Only 21 Million': 'Kun 21 millioner',
 'What makes something work well as money, and scarcity: there will only ever be 21 million bitcoin.': 'Hvad der gør '
                                                                                                       'noget godt som '
                                                                                                       'penge, og '
                                                                                                       'knaphed: der '
                                                                                                       'vil aldrig '
                                                                                                       'findes mere '
                                                                                                       'end 21 '
                                                                                                       'millioner '
                                                                                                       'bitcoin.',
 "Piggy's Secret Seal": 'Piggys hemmelige segl',
 'Codes hide messages, and good keys come from real randomness. A digital signature, made with a private key that is never shared, proves who sent a message.': 'Koder '
                                                                                                                                                                'gemmer '
                                                                                                                                                                'beskeder, '
                                                                                                                                                                'og '
                                                                                                                                                                'gode '
                                                                                                                                                                'nøgler '
                                                                                                                                                                'kommer '
                                                                                                                                                                'fra '
                                                                                                                                                                'ægte '
                                                                                                                                                                'tilfældighed. '
                                                                                                                                                                'En '
                                                                                                                                                                'digital '
                                                                                                                                                                'signatur, '
                                                                                                                                                                'lavet '
                                                                                                                                                                'med '
                                                                                                                                                                'en '
                                                                                                                                                                'privat '
                                                                                                                                                                'nøgle, '
                                                                                                                                                                'som '
                                                                                                                                                                'man '
                                                                                                                                                                'aldrig '
                                                                                                                                                                'deler, '
                                                                                                                                                                'beviser, '
                                                                                                                                                                'hvem '
                                                                                                                                                                'der '
                                                                                                                                                                'har '
                                                                                                                                                                'sendt '
                                                                                                                                                                'en '
                                                                                                                                                                'besked.',
 'Spot the Scam!': 'Find svindlen!',
 'Online safety: use a nym, keep personal details private, never share seed words or keys.': 'Sikkerhed på nettet: '
                                                                                             'brug et nym, hold '
                                                                                             'personlige oplysninger '
                                                                                             'for dig selv, del aldrig '
                                                                                             'seed-ord eller nøgler.',
 'Who Finds the Block?': 'Hvem finder blokken?',
 'Build a Block': 'Byg en blok',
 'How the network agrees and stays safe: a new block about every 10 minutes, miners, fees and the halving.': 'Hvordan '
                                                                                                             'netværket '
                                                                                                             'bliver '
                                                                                                             'enigt og '
                                                                                                             'holdes '
                                                                                                             'sikkert: '
                                                                                                             'en ny '
                                                                                                             'blok '
                                                                                                             'cirka '
                                                                                                             'hvert '
                                                                                                             '10. '
                                                                                                             'minut, '
                                                                                                             'minere, '
                                                                                                             'gebyrer '
                                                                                                             'og '
                                                                                                             'halveringen.',
 'Smart Saver certificate': 'Klog Sparer-diplom',
 'Creativity, a quiz to look back on what they learnt, a real saving goal to track at home, and a certificate to celebrate.': 'Kreativitet, '
                                                                                                                              'en '
                                                                                                                              'quiz '
                                                                                                                              'til '
                                                                                                                              'at '
                                                                                                                              'se '
                                                                                                                              'tilbage '
                                                                                                                              'på '
                                                                                                                              'det '
                                                                                                                              'lærte, '
                                                                                                                              'et '
                                                                                                                              'rigtigt '
                                                                                                                              'sparemål '
                                                                                                                              'at '
                                                                                                                              'følge '
                                                                                                                              'derhjemme '
                                                                                                                              'og '
                                                                                                                              'et '
                                                                                                                              'diplom '
                                                                                                                              'at '
                                                                                                                              'fejre '
                                                                                                                              'med.',
 'Print single pages: every activity works on its own.': 'Print enkelte sider: hver aktivitet kan bruges for sig.',
 'The dice race (Who Finds the Block?) works best in groups of 3-4. Every miner needs two dice.': 'Terningeløbet (Hvem '
                                                                                                  'finder blokken?) '
                                                                                                  'virker bedst i '
                                                                                                  'grupper på 3-4. '
                                                                                                  'Hver miner skal '
                                                                                                  'bruge to terninger.',
 'The TALK ABOUT IT AT HOME boxes make good homework conversation starters.': 'Boksene SNAK OM DET DERHJEMME er gode '
                                                                              'samtalestartere som lektie.',
 'The answers are at the back of the book.': 'Svarene står bagerst i bogen.',
 'Using it in class': 'Brug i klassen',
 'A note on safety': 'Om sikkerhed',
 'We never ask children to buy, hold or send real bitcoin. Every activity uses play money and pretend keys only. A real wallet is only for later, set up together with a trusted grown-up.': 'Vi '
                                                                                                                                                                                             'beder '
                                                                                                                                                                                             'aldrig '
                                                                                                                                                                                             'børn '
                                                                                                                                                                                             'om '
                                                                                                                                                                                             'at '
                                                                                                                                                                                             'købe, '
                                                                                                                                                                                             'gemme '
                                                                                                                                                                                             'eller '
                                                                                                                                                                                             'sende '
                                                                                                                                                                                             'rigtige '
                                                                                                                                                                                             'bitcoin. '
                                                                                                                                                                                             'Alle '
                                                                                                                                                                                             'aktiviteter '
                                                                                                                                                                                             'bruger '
                                                                                                                                                                                             'kun '
                                                                                                                                                                                             'legepenge '
                                                                                                                                                                                             'og '
                                                                                                                                                                                             'legenøgler. '
                                                                                                                                                                                             'En '
                                                                                                                                                                                             'rigtig '
                                                                                                                                                                                             'tegnebog '
                                                                                                                                                                                             'kommer '
                                                                                                                                                                                             'først '
                                                                                                                                                                                             'senere '
                                                                                                                                                                                             'og '
                                                                                                                                                                                             'sættes '
                                                                                                                                                                                             'op '
                                                                                                                                                                                             'sammen '
                                                                                                                                                                                             'med '
                                                                                                                                                                                             'en '
                                                                                                                                                                                             'voksen, '
                                                                                                                                                                                             'man '
                                                                                                                                                                                             'stoler '
                                                                                                                                                                                             'på.',
 'Lightning Piggy has a bag of acorns, but he really wants a kite! At the Swap Shop there is no money. A hero will only swap if they WANT what Piggy HAS.': 'Lightning '
                                                                                                                                                            'Piggy '
                                                                                                                                                            'har '
                                                                                                                                                            'agern, '
                                                                                                                                                            'men '
                                                                                                                                                            'han '
                                                                                                                                                            'vil '
                                                                                                                                                            'så '
                                                                                                                                                            'gerne '
                                                                                                                                                            'have '
                                                                                                                                                            'en '
                                                                                                                                                            'drage! '
                                                                                                                                                            'I '
                                                                                                                                                            'Byttebutikken '
                                                                                                                                                            'er '
                                                                                                                                                            'der '
                                                                                                                                                            'ingen '
                                                                                                                                                            'penge. '
                                                                                                                                                            'En '
                                                                                                                                                            'helt '
                                                                                                                                                            'bytter '
                                                                                                                                                            'kun, '
                                                                                                                                                            'hvis '
                                                                                                                                                            'helten '
                                                                                                                                                            'VIL '
                                                                                                                                                            'HAVE '
                                                                                                                                                            'det, '
                                                                                                                                                            'Piggy '
                                                                                                                                                            'HAR.',
 '1. Meet the market': '1. Mød markedet',
 '2. Find the trading chain': '2. Find byttekæden',
 '3. Now the market uses sats!': '3. Nu bruger markedet sats!',
 'Write who Piggy swaps with, in order, and what he gets each time. Clever trick: start at the kite and work backwards! Who has the kite? What do they want?': 'Skriv, '
                                                                                                                                                               'hvem '
                                                                                                                                                               'Piggy '
                                                                                                                                                               'bytter '
                                                                                                                                                               'med, '
                                                                                                                                                               'i '
                                                                                                                                                               'den '
                                                                                                                                                               'rigtige '
                                                                                                                                                               'rækkefølge, '
                                                                                                                                                               'og '
                                                                                                                                                               'hvad '
                                                                                                                                                               'han '
                                                                                                                                                               'får '
                                                                                                                                                               'hver '
                                                                                                                                                               'gang. '
                                                                                                                                                               'Smart '
                                                                                                                                                               'trick: '
                                                                                                                                                               'start '
                                                                                                                                                               'ved '
                                                                                                                                                               'dragen, '
                                                                                                                                                               'og '
                                                                                                                                                               'arbejd '
                                                                                                                                                               'baglæns! '
                                                                                                                                                               'Hvem '
                                                                                                                                                               'har '
                                                                                                                                                               'dragen? '
                                                                                                                                                               'Hvad '
                                                                                                                                                               'vil '
                                                                                                                                                               'helten '
                                                                                                                                                               'have?',
 'Swap with:': 'Byt med:',
 'Piggy gets:': 'Piggy får:',
 'How many swaps did Piggy need?': 'Hvor mange gange skulle Piggy bytte?',
 'Everyone in the market now buys and sells for sats. Lightning Piggy has 50 sats in his piggy bank, and Schifty sells the kite for 30 sats.': 'Nu '
                                                                                                                                               'køber '
                                                                                                                                               'og '
                                                                                                                                               'sælger '
                                                                                                                                               'alle '
                                                                                                                                               'på '
                                                                                                                                               'markedet '
                                                                                                                                               'for '
                                                                                                                                               'sats. '
                                                                                                                                               'Lightning '
                                                                                                                                               'Piggy '
                                                                                                                                               'har '
                                                                                                                                               '50 '
                                                                                                                                               'sats '
                                                                                                                                               'i '
                                                                                                                                               'sin '
                                                                                                                                               'sparegris, '
                                                                                                                                               'og '
                                                                                                                                               'Schifty '
                                                                                                                                               'sælger '
                                                                                                                                               'dragen '
                                                                                                                                               'for '
                                                                                                                                               '30 '
                                                                                                                                               'sats.',
 'a) How many trades does Piggy need now to get the kite?': 'a) Hvor mange handler skal Piggy nu bruge for at få '
                                                            'dragen?',
 'b) Piggy buys the kite. How many sats does he have left?': 'b) Piggy køber dragen. Hvor mange sats har han tilbage?',
 "c) Then Lightning Squirrel buys Piggy's acorns for 15 sats. How many sats does Piggy have now?": 'c) Bagefter køber '
                                                                                                   'Lightning Squirrel '
                                                                                                   'Piggys agern for '
                                                                                                   '15 sats. Hvor '
                                                                                                   'mange sats har '
                                                                                                   'Piggy nu?',
 'Swapping only works when BOTH of you want what the other one has, and that is rare! Sats are something everyone accepts, so one step is enough.': 'At '
                                                                                                                                                    'bytte '
                                                                                                                                                    'virker '
                                                                                                                                                    'kun, '
                                                                                                                                                    'når '
                                                                                                                                                    'I '
                                                                                                                                                    'BEGGE '
                                                                                                                                                    'vil '
                                                                                                                                                    'have '
                                                                                                                                                    'det, '
                                                                                                                                                    'den '
                                                                                                                                                    'anden '
                                                                                                                                                    'har, '
                                                                                                                                                    'og '
                                                                                                                                                    'det '
                                                                                                                                                    'sker '
                                                                                                                                                    'sjældent! '
                                                                                                                                                    'Sats '
                                                                                                                                                    'er '
                                                                                                                                                    'noget, '
                                                                                                                                                    'alle '
                                                                                                                                                    'tager '
                                                                                                                                                    'imod, '
                                                                                                                                                    'så '
                                                                                                                                                    'ét '
                                                                                                                                                    'skridt '
                                                                                                                                                    'er '
                                                                                                                                                    'nok.',
 'If there was no money, what could your family swap to get a loaf of bread?': 'Hvis der ikke fandtes penge, hvad '
                                                                               'kunne din familie så bytte for at få '
                                                                               'et brød?',
 'has': 'har',
 'wants': 'vil have',
 'acorns': 'agern',
 'kite': 'drage',
 'carrot': 'gulerod',
 'ball': 'bold',
 'banana': 'banan',
 'fish': 'fisk',
 'moon rock': 'månesten',
 "2) {chain}. That is {n} swaps. Lightning Penguin is a dead end: her fish only gets Hodlnaut's moon rock, and nobody wants a moon rock.  3) a) Just 1 trade: Piggy pays with sats.  b) {s} - {p} = {l} sats  c) {l} + {q} = {t} sats": '2) '
                                                                                                                                                                                                                                        '{chain}. '
                                                                                                                                                                                                                                        'Det '
                                                                                                                                                                                                                                        'er '
                                                                                                                                                                                                                                        '{n} '
                                                                                                                                                                                                                                        'byttehandler. '
                                                                                                                                                                                                                                        'Lightning '
                                                                                                                                                                                                                                        'Penguin '
                                                                                                                                                                                                                                        'er '
                                                                                                                                                                                                                                        'en '
                                                                                                                                                                                                                                        'blindgyde: '
                                                                                                                                                                                                                                        'hendes '
                                                                                                                                                                                                                                        'fisk '
                                                                                                                                                                                                                                        'giver '
                                                                                                                                                                                                                                        'kun '
                                                                                                                                                                                                                                        'Hodlnauts '
                                                                                                                                                                                                                                        'månesten, '
                                                                                                                                                                                                                                        'og '
                                                                                                                                                                                                                                        'ingen '
                                                                                                                                                                                                                                        'vil '
                                                                                                                                                                                                                                        'have '
                                                                                                                                                                                                                                        'en '
                                                                                                                                                                                                                                        'månesten.  '
                                                                                                                                                                                                                                        '3) '
                                                                                                                                                                                                                                        'a) '
                                                                                                                                                                                                                                        'Kun '
                                                                                                                                                                                                                                        '1 '
                                                                                                                                                                                                                                        'handel: '
                                                                                                                                                                                                                                        'Piggy '
                                                                                                                                                                                                                                        'betaler '
                                                                                                                                                                                                                                        'med '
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
 'Lightning Piggy earned 10 sats for chores. Spend them now, or save them for later?': 'Lightning Piggy har tjent 10 '
                                                                                       'sats for sine pligter. Bruge '
                                                                                       'dem nu eller spare op?',
 '1. Two paths': '1. To veje',
 '10 sats': '10 sats',
 'Path A: Spend now': 'Vej A: Brug dem nu',
 'He buys a sweet for 10 sats. Yum!': 'Han køber et stykke slik for 10 sats. Mums!',
 'Sats left:': 'Sats tilbage:',
 'Path B: Save for later': 'Vej B: Spar op til senere',
 'He saves 10 sats every week.': 'Han sparer 10 sats hver uge.',
 'Week': 'Uge',
 'sats saved': 'sats sparet',
 'Kite: 40 sats': 'Drage: 40 sats',
 'In week': 'I uge',
 'he can buy it!': 'kan han købe den!',
 '2. Would you rather...?': '2. Hvad vil du helst...?',
 'There is no wrong answer! Tick one, then write why.': 'Der er ikke noget forkert svar! Sæt et kryds, og skriv '
                                                        'hvorfor.',
 '1 sticker today': '1 klistermærke i dag',
 '3 stickers on Saturday': '3 klistermærker på lørdag',
 'Eat 1 sunflower seed now': 'Spise 1 solsikkekerne nu',
 'Plant it and grow a sunflower full of seeds': 'Plante den og få en solsikke fuld af kerner',
 '1 biscuit now': '1 småkage nu',
 'Bake a whole tray of biscuits together later': 'Bage en hel plade småkager sammen senere',
 'or': 'eller',
 'Because...': 'Fordi...',
 "3. Lightning Squirrel's winter nuts": '3. Lightning Squirrels vinternødder',
 'Every autumn, Lightning Squirrel finds lots of nuts. She eats some now, because she is hungry. She hides the rest in a hollow tree. When the snow comes, she has plenty to eat, and some to share!': 'Hvert '
                                                                                                                                                                                                       'efterår '
                                                                                                                                                                                                       'finder '
                                                                                                                                                                                                       'Lightning '
                                                                                                                                                                                                       'Squirrel '
                                                                                                                                                                                                       'masser '
                                                                                                                                                                                                       'af '
                                                                                                                                                                                                       'nødder. '
                                                                                                                                                                                                       'Hun '
                                                                                                                                                                                                       'spiser '
                                                                                                                                                                                                       'nogle '
                                                                                                                                                                                                       'med '
                                                                                                                                                                                                       'det '
                                                                                                                                                                                                       'samme, '
                                                                                                                                                                                                       'fordi '
                                                                                                                                                                                                       'hun '
                                                                                                                                                                                                       'er '
                                                                                                                                                                                                       'sulten. '
                                                                                                                                                                                                       'Resten '
                                                                                                                                                                                                       'gemmer '
                                                                                                                                                                                                       'hun '
                                                                                                                                                                                                       'i '
                                                                                                                                                                                                       'et '
                                                                                                                                                                                                       'hult '
                                                                                                                                                                                                       'træ. '
                                                                                                                                                                                                       'Når '
                                                                                                                                                                                                       'sneen '
                                                                                                                                                                                                       'kommer, '
                                                                                                                                                                                                       'har '
                                                                                                                                                                                                       'hun '
                                                                                                                                                                                                       'masser '
                                                                                                                                                                                                       'at '
                                                                                                                                                                                                       'spise, '
                                                                                                                                                                                                       'og '
                                                                                                                                                                                                       'noget '
                                                                                                                                                                                                       'at '
                                                                                                                                                                                                       'dele '
                                                                                                                                                                                                       'ud '
                                                                                                                                                                                                       'af!',
 'She hides 5 nuts a day for 6 days. How many nuts are in her tree?': 'Hun gemmer 5 nødder om dagen i 6 dage. Hvor '
                                                                      'mange nødder er der i hendes træ?',
 '4. My savings goal': '4. Mit sparemål',
 'Row c) is your own goal!': 'Række c) er dit eget mål!',
 'If I save': 'Hvis jeg sparer',
 'sats a week, I reach': 'sats om ugen, har jeg',
 'sats in': 'sats efter',
 'weeks.': 'uger.',
 'Patience is a superpower! But spending on things you need or love is fine too.': 'Tålmodighed er en superkraft! Men '
                                                                                   'det er også helt fint at bruge '
                                                                                   'sats på ting, du har brug for '
                                                                                   'eller holder af.',
 'What is something worth waiting for? And what is worth having right now?': 'Hvad er værd at vente på? Og hvad er '
                                                                             'værd at have lige nu?',
 "1) Path A: {} sats left. Path B: week 2 = {}, week 3 = {}, week 4 = {} sats, so he can buy the kite in week {}. Both paths are fine: it's your choice!  2) Any answer is right if you say why.  3) {} x {} = {} nuts  4) a) {} / {} = {} weeks  b) {} / {} = {} weeks": '1) '
                                                                                                                                                                                                                                                                          'Vej '
                                                                                                                                                                                                                                                                          'A: '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'sats '
                                                                                                                                                                                                                                                                          'tilbage. '
                                                                                                                                                                                                                                                                          'Vej '
                                                                                                                                                                                                                                                                          'B: '
                                                                                                                                                                                                                                                                          'uge '
                                                                                                                                                                                                                                                                          '2 '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{}, '
                                                                                                                                                                                                                                                                          'uge '
                                                                                                                                                                                                                                                                          '3 '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{}, '
                                                                                                                                                                                                                                                                          'uge '
                                                                                                                                                                                                                                                                          '4 '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'sats, '
                                                                                                                                                                                                                                                                          'så '
                                                                                                                                                                                                                                                                          'han '
                                                                                                                                                                                                                                                                          'kan '
                                                                                                                                                                                                                                                                          'købe '
                                                                                                                                                                                                                                                                          'dragen '
                                                                                                                                                                                                                                                                          'i '
                                                                                                                                                                                                                                                                          'uge '
                                                                                                                                                                                                                                                                          '{}. '
                                                                                                                                                                                                                                                                          'Begge '
                                                                                                                                                                                                                                                                          'veje '
                                                                                                                                                                                                                                                                          'er '
                                                                                                                                                                                                                                                                          'fine: '
                                                                                                                                                                                                                                                                          'det '
                                                                                                                                                                                                                                                                          'er '
                                                                                                                                                                                                                                                                          'dit '
                                                                                                                                                                                                                                                                          'valg!  '
                                                                                                                                                                                                                                                                          '2) '
                                                                                                                                                                                                                                                                          'Alle '
                                                                                                                                                                                                                                                                          'svar '
                                                                                                                                                                                                                                                                          'er '
                                                                                                                                                                                                                                                                          'rigtige, '
                                                                                                                                                                                                                                                                          'hvis '
                                                                                                                                                                                                                                                                          'du '
                                                                                                                                                                                                                                                                          'siger '
                                                                                                                                                                                                                                                                          'hvorfor.  '
                                                                                                                                                                                                                                                                          '3) '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'x '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'nødder  '
                                                                                                                                                                                                                                                                          '4) '
                                                                                                                                                                                                                                                                          'a) '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '/ '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'uger  '
                                                                                                                                                                                                                                                                          'b) '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '/ '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          '= '
                                                                                                                                                                                                                                                                          '{} '
                                                                                                                                                                                                                                                                          'uger',
 'Money': 'Penge',
 'The Money Test': 'Pengetesten',
 'People have used shells, salt and even giant stones as money. Which things work best? Put a tick (✓) in a box for YES, or a cross (X) for NO.': 'Folk '
                                                                                                                                                  'har '
                                                                                                                                                  'brugt '
                                                                                                                                                  'skaller, '
                                                                                                                                                  'salt '
                                                                                                                                                  'og '
                                                                                                                                                  'endda '
                                                                                                                                                  'kæmpestore '
                                                                                                                                                  'sten '
                                                                                                                                                  'som '
                                                                                                                                                  'penge. '
                                                                                                                                                  'Hvad '
                                                                                                                                                  'virker '
                                                                                                                                                  'bedst? '
                                                                                                                                                  'Sæt '
                                                                                                                                                  'et '
                                                                                                                                                  'flueben '
                                                                                                                                                  '(✓) '
                                                                                                                                                  'i '
                                                                                                                                                  'en '
                                                                                                                                                  'boks '
                                                                                                                                                  'for '
                                                                                                                                                  'JA '
                                                                                                                                                  'eller '
                                                                                                                                                  'et '
                                                                                                                                                  'kryds '
                                                                                                                                                  '(X) '
                                                                                                                                                  'for '
                                                                                                                                                  'NEJ.',
 'Hard to make more': 'Svært at lave mere af',
 'Lasts a long time': 'Holder længe',
 'Quick to send far away': 'Hurtig at sende langt væk',
 'Splits into small bits': 'Kan deles i små bidder',
 'Apples': 'Æbler',
 'Sand': 'Sand',
 'Seashells': 'Muslingeskaller',
 'Gold': 'Guld',
 'Paper stickers anyone can print': 'Klistermærker af papir, som alle kan printe',
 'Bitcoin': 'Bitcoin',
 'trees grow more every year, apples go rotten, they are heavy to send, and cut pieces go brown': 'træerne giver nye '
                                                                                                  'hvert år, æbler '
                                                                                                  'rådner, de er tunge '
                                                                                                  'at sende, og skårne '
                                                                                                  'stykker bliver '
                                                                                                  'brune',
 'it lasts and splits into tiny grains, but beaches are full of it, so anyone can get more': 'det holder og kan deles '
                                                                                             'i bittesmå korn, men '
                                                                                             'strandene er fulde af '
                                                                                             'det, så alle kan få mere',
 'they last, but the sea keeps washing up more, and a broken shell is just broken': 'de holder, men havet skyller hele '
                                                                                    'tiden flere op, og en knækket '
                                                                                    'skal er bare knækket',
 'hard to dig up and it never rusts, but it is heavy to send far and hard to cut into exact tiny bits': 'svært at '
                                                                                                        'grave op, og '
                                                                                                        'det ruster '
                                                                                                        'aldrig, men '
                                                                                                        'det er tungt '
                                                                                                        'at sende '
                                                                                                        'langt og '
                                                                                                        'svært at '
                                                                                                        'skære i '
                                                                                                        'præcise små '
                                                                                                        'stykker',
 'anyone can print more, paper tears and fades, and a cut sticker is just a ruined sticker': 'alle kan printe flere, '
                                                                                             'papir går i stykker og '
                                                                                             'falmer, og et klippet '
                                                                                             'klistermærke er bare '
                                                                                             'ødelagt',
 'only 21 million ever, kept on thousands of computers, sent around the world in minutes, and splits into 100,000,000 sats': 'kun '
                                                                                                                             '21 '
                                                                                                                             'millioner '
                                                                                                                             'nogensinde, '
                                                                                                                             'gemt '
                                                                                                                             'på '
                                                                                                                             'tusindvis '
                                                                                                                             'af '
                                                                                                                             'computere, '
                                                                                                                             'sendt '
                                                                                                                             'jorden '
                                                                                                                             'rundt '
                                                                                                                             'på '
                                                                                                                             'få '
                                                                                                                             'minutter, '
                                                                                                                             'og '
                                                                                                                             'kan '
                                                                                                                             'deles '
                                                                                                                             'i '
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
                                                                                                                                                                    'bitcoin  '
                                                                                                                                                                    'c) '
                                                                                                                                                                    '1.500.000 '
                                                                                                                                                                    'x '
                                                                                                                                                                    '100.000.000 '
                                                                                                                                                                    '= '
                                                                                                                                                                    '150.000.000.000.000 '
                                                                                                                                                                    'sats',
 "Lightning Lion's class earns golden stickers for being kind. Everyone loves them, because they are hard to get. Then Craig the trickster rat finds the sticker printer and prints 10,000 more!": 'Lightning '
                                                                                                                                                                                                   'Lions '
                                                                                                                                                                                                   'klasse '
                                                                                                                                                                                                   'får '
                                                                                                                                                                                                   'guldklistermærker, '
                                                                                                                                                                                                   'når '
                                                                                                                                                                                                   'de '
                                                                                                                                                                                                   'er '
                                                                                                                                                                                                   'søde '
                                                                                                                                                                                                   'ved '
                                                                                                                                                                                                   'hinanden. '
                                                                                                                                                                                                   'Alle '
                                                                                                                                                                                                   'elsker '
                                                                                                                                                                                                   'dem, '
                                                                                                                                                                                                   'fordi '
                                                                                                                                                                                                   'de '
                                                                                                                                                                                                   'er '
                                                                                                                                                                                                   'svære '
                                                                                                                                                                                                   'at '
                                                                                                                                                                                                   'få. '
                                                                                                                                                                                                   'Men '
                                                                                                                                                                                                   'så '
                                                                                                                                                                                                   'finder '
                                                                                                                                                                                                   'Craig, '
                                                                                                                                                                                                   'den '
                                                                                                                                                                                                   'snu '
                                                                                                                                                                                                   'rotte, '
                                                                                                                                                                                                   'klistermærkeprinteren '
                                                                                                                                                                                                   'og '
                                                                                                                                                                                                   'printer '
                                                                                                                                                                                                   '10.000 '
                                                                                                                                                                                                   'flere!',
 'If anyone could print more golden stickers, would they still be special? Why?': 'Hvis alle kunne printe flere '
                                                                                  'guldklistermærker, ville de så '
                                                                                  'stadig være noget særligt? Hvorfor?',
 'Bitcoin is different: there will only ever be 21 million bitcoin, and nobody can print more, not even Satoshi! Thousands of computers all over the world check the rules.': 'Bitcoin '
                                                                                                                                                                              'er '
                                                                                                                                                                              'anderledes: '
                                                                                                                                                                              'Der '
                                                                                                                                                                              'vil '
                                                                                                                                                                              'aldrig '
                                                                                                                                                                              'findes '
                                                                                                                                                                              'mere '
                                                                                                                                                                              'end '
                                                                                                                                                                              '21 '
                                                                                                                                                                              'millioner '
                                                                                                                                                                              'bitcoin, '
                                                                                                                                                                              'og '
                                                                                                                                                                              'ingen '
                                                                                                                                                                              'kan '
                                                                                                                                                                              'printe '
                                                                                                                                                                              'flere, '
                                                                                                                                                                              'ikke '
                                                                                                                                                                              'engang '
                                                                                                                                                                              'Satoshi! '
                                                                                                                                                                              'Tusindvis '
                                                                                                                                                                              'af '
                                                                                                                                                                              'computere '
                                                                                                                                                                              'over '
                                                                                                                                                                              'hele '
                                                                                                                                                                              'verden '
                                                                                                                                                                              'tjekker '
                                                                                                                                                                              'reglerne.',
 'a) 1 bitcoin = 100,000,000 sats. How many sats will there ever be? (21,000,000 x 100,000,000)': 'a) 1 bitcoin = '
                                                                                                  '100.000.000 sats. '
                                                                                                  'Hvor mange sats vil '
                                                                                                  'der i alt '
                                                                                                  'nogensinde være? '
                                                                                                  '(21.000.000 x '
                                                                                                  '100.000.000)',
 'b) Imagine {} bitcoin have been found so far. How many are still left to find?': 'b) Forestil dig, at {} bitcoin er '
                                                                                   'fundet indtil nu. Hvor mange '
                                                                                   'mangler der stadig at blive '
                                                                                   'fundet?',
 'c) How many sats are in the bitcoin still left to find?': 'c) Hvor mange sats er de bitcoin, der mangler at blive '
                                                            'fundet?',
 'If you were stuck on a desert island, what would you use as money? Which boxes of the Money Test would it tick?': 'Hvis '
                                                                                                                    'du '
                                                                                                                    'var '
                                                                                                                    'strandet '
                                                                                                                    'på '
                                                                                                                    'en '
                                                                                                                    'øde '
                                                                                                                    'ø, '
                                                                                                                    'hvad '
                                                                                                                    'ville '
                                                                                                                    'du '
                                                                                                                    'så '
                                                                                                                    'bruge '
                                                                                                                    'som '
                                                                                                                    'penge? '
                                                                                                                    'Hvilke '
                                                                                                                    'bokse '
                                                                                                                    'i '
                                                                                                                    'Pengetesten '
                                                                                                                    'ville '
                                                                                                                    'det '
                                                                                                                    'få '
                                                                                                                    'flueben '
                                                                                                                    'i?',
 '1) The boxes in order: hard to make more / lasts a long time / quick to send far / splits into small bits. ': '1) '
                                                                                                                'Boksene '
                                                                                                                'i '
                                                                                                                'rækkefølge: '
                                                                                                                'svær '
                                                                                                                'at '
                                                                                                                'lave '
                                                                                                                'mere '
                                                                                                                'af / '
                                                                                                                'holder '
                                                                                                                'længe '
                                                                                                                '/ '
                                                                                                                'hurtig '
                                                                                                                'at '
                                                                                                                'sende '
                                                                                                                'langt '
                                                                                                                '/ kan '
                                                                                                                'deles '
                                                                                                                'i små '
                                                                                                                'bidder. ',
 'Some boxes are tricky: if you can explain a different answer, that counts too. The reasons matter most!': 'Nogle '
                                                                                                            'bokse er '
                                                                                                            'svære: '
                                                                                                            'Hvis du '
                                                                                                            'kan '
                                                                                                            'forklare '
                                                                                                            'et andet '
                                                                                                            'svar, '
                                                                                                            'tæller '
                                                                                                            'det også. '
                                                                                                            'Det er '
                                                                                                            'grundene, '
                                                                                                            'der '
                                                                                                            'betyder '
                                                                                                            'mest!',
 '  2) Any honest answer is good! If anyone can print more, they stop being special.  ': '  2) Alle ærlige svar er '
                                                                                         'gode! Hvis alle kan printe '
                                                                                         'flere, er de ikke noget '
                                                                                         'særligt længere.  ',
 'Digital signatures': 'Digitale signaturer',
 'Lightning Piggy closes his letters with a seal. But tricksters copy seals! Learn how a seal works, then find out which letters Piggy really sent.': 'Lightning '
                                                                                                                                                      'Piggy '
                                                                                                                                                      'lukker '
                                                                                                                                                      'sine '
                                                                                                                                                      'breve '
                                                                                                                                                      'med '
                                                                                                                                                      'et '
                                                                                                                                                      'segl. '
                                                                                                                                                      'Men '
                                                                                                                                                      'snydere '
                                                                                                                                                      'kopierer '
                                                                                                                                                      'segl! '
                                                                                                                                                      'Lær, '
                                                                                                                                                      'hvordan '
                                                                                                                                                      'et '
                                                                                                                                                      'segl '
                                                                                                                                                      'virker, '
                                                                                                                                                      'og '
                                                                                                                                                      'find '
                                                                                                                                                      'så '
                                                                                                                                                      'ud '
                                                                                                                                                      'af, '
                                                                                                                                                      'hvilke '
                                                                                                                                                      'breve '
                                                                                                                                                      'Piggy '
                                                                                                                                                      'virkelig '
                                                                                                                                                      'har '
                                                                                                                                                      'sendt.',
 'Piggy has a secret stamp. He never shows it and never shares it. It is like a private key.': 'Piggy har et hemmeligt '
                                                                                               'stempel. Han viser det '
                                                                                               'aldrig og deler det '
                                                                                               'aldrig. Det er ligesom '
                                                                                               'en privat nøgle.',
 'Everyone has seen what his seal print looks like. It is like a public key, so anyone can check a letter.': 'Alle har '
                                                                                                             'set, '
                                                                                                             'hvordan '
                                                                                                             'hans '
                                                                                                             'seglaftryk '
                                                                                                             'ser ud. '
                                                                                                             'Det er '
                                                                                                             'ligesom '
                                                                                                             'en '
                                                                                                             'offentlig '
                                                                                                             'nøgle, '
                                                                                                             'så alle '
                                                                                                             'kan '
                                                                                                             'tjekke '
                                                                                                             'et brev.',
 "Bitcoin's seals are even cleverer than wax: each seal fits only its own message. If anyone changes even one word after sealing, the check fails!": 'Bitcoins '
                                                                                                                                                     'segl '
                                                                                                                                                     'er '
                                                                                                                                                     'endnu '
                                                                                                                                                     'klogere '
                                                                                                                                                     'end '
                                                                                                                                                     'voks: '
                                                                                                                                                     'hvert '
                                                                                                                                                     'segl '
                                                                                                                                                     'passer '
                                                                                                                                                     'kun '
                                                                                                                                                     'til '
                                                                                                                                                     'sin '
                                                                                                                                                     'egen '
                                                                                                                                                     'besked. '
                                                                                                                                                     'Hvis '
                                                                                                                                                     'nogen '
                                                                                                                                                     'ændrer '
                                                                                                                                                     'bare '
                                                                                                                                                     'ét '
                                                                                                                                                     'ord '
                                                                                                                                                     'efter '
                                                                                                                                                     'forseglingen, '
                                                                                                                                                     'går '
                                                                                                                                                     'tjekket '
                                                                                                                                                     'galt!',
 "Piggy's public seal print": 'Piggys offentlige seglaftryk',
 'Real or fake? Check each seal print!': 'Ægte eller falsk? Tjek hvert seglaftryk!',
 "Compare each seal with Piggy's public seal print. Tick Real or Fake, and write why.": 'Sammenlign hvert segl med '
                                                                                        'Piggys offentlige seglaftryk. '
                                                                                        'Sæt kryds ved Ægte eller '
                                                                                        'Falsk, og skriv hvorfor.',
 'Real': 'Ægte',
 'Fake': 'Falsk',
 'Why?': 'Hvorfor?',
 'Dear Hodlnaut, thank you for the lightning headlight! It helps me find my way.': 'Kære Hodlnaut! Tak for '
                                                                                   'lyn-pandelampen! Den hjælper mig '
                                                                                   'med at finde vej.',
 'Dear Schifty, OK, you can have my headlight. I will take your lump of rock.': 'Kære Schifty! OK, du må få min '
                                                                                'pandelampe. Jeg tager din klump sten.',
 'Dear Craig, I would love to visit the nest of killer ants. See you there!': 'Kære Craig! Jeg vil så gerne besøge '
                                                                              'reden med dræbermyrer. Vi ses der!',
 'Dear White Rabbit, thank you for the map! It led me to the Chamber of Answers.': 'Kære Hvide Kanin! Tak for kortet! '
                                                                                   'Det førte mig til Svarenes Kammer.',
 'Dear Torogoz, please send [10|1,000] sats to Craig for helping me.': 'Kære Torogoz! Send venligst [10|1.000] sats '
                                                                       'til Craig, fordi han hjalp mig.',
 'Dear Hal, please tell me your secret key, so I can keep it safe for you.': 'Kære Hal! Fortæl mig din hemmelige '
                                                                             'nøgle, så jeg kan passe godt på den for '
                                                                             'dig.',
 "Secret codes hide a message. A seal proves who sent it. Bitcoin uses seals (digital signatures): payments are not hidden, but only the owner of the secret key can sign them, and everyone can check. That's why you never share your secret key or seed words.": 'Hemmelige '
                                                                                                                                                                                                                                                                    'koder '
                                                                                                                                                                                                                                                                    'skjuler '
                                                                                                                                                                                                                                                                    'en '
                                                                                                                                                                                                                                                                    'besked. '
                                                                                                                                                                                                                                                                    'Et '
                                                                                                                                                                                                                                                                    'segl '
                                                                                                                                                                                                                                                                    'beviser, '
                                                                                                                                                                                                                                                                    'hvem '
                                                                                                                                                                                                                                                                    'der '
                                                                                                                                                                                                                                                                    'sendte '
                                                                                                                                                                                                                                                                    'den. '
                                                                                                                                                                                                                                                                    'Bitcoin '
                                                                                                                                                                                                                                                                    'bruger '
                                                                                                                                                                                                                                                                    'segl '
                                                                                                                                                                                                                                                                    '(digitale '
                                                                                                                                                                                                                                                                    'signaturer): '
                                                                                                                                                                                                                                                                    'betalinger '
                                                                                                                                                                                                                                                                    'er '
                                                                                                                                                                                                                                                                    'ikke '
                                                                                                                                                                                                                                                                    'skjulte, '
                                                                                                                                                                                                                                                                    'men '
                                                                                                                                                                                                                                                                    'kun '
                                                                                                                                                                                                                                                                    'ejeren '
                                                                                                                                                                                                                                                                    'af '
                                                                                                                                                                                                                                                                    'den '
                                                                                                                                                                                                                                                                    'hemmelige '
                                                                                                                                                                                                                                                                    'nøgle '
                                                                                                                                                                                                                                                                    'kan '
                                                                                                                                                                                                                                                                    'underskrive '
                                                                                                                                                                                                                                                                    'dem, '
                                                                                                                                                                                                                                                                    'og '
                                                                                                                                                                                                                                                                    'alle '
                                                                                                                                                                                                                                                                    'kan '
                                                                                                                                                                                                                                                                    'tjekke '
                                                                                                                                                                                                                                                                    'dem. '
                                                                                                                                                                                                                                                                    'Derfor '
                                                                                                                                                                                                                                                                    'deler '
                                                                                                                                                                                                                                                                    'du '
                                                                                                                                                                                                                                                                    'aldrig '
                                                                                                                                                                                                                                                                    'din '
                                                                                                                                                                                                                                                                    'hemmelige '
                                                                                                                                                                                                                                                                    'nøgle '
                                                                                                                                                                                                                                                                    'eller '
                                                                                                                                                                                                                                                                    'din '
                                                                                                                                                                                                                                                                    'seed-frase.',
 'Design your own seal!': 'Design dit eget segl!',
 'Draw a picture in the middle and a secret pattern of dots around it.': 'Tegn et billede i midten og et hemmeligt '
                                                                         'mønster af prikker rundt om det.',
 'Where have you seen a signature or a stamp used to show who sent something? Could someone copy it?': 'Hvor har du '
                                                                                                       'set en '
                                                                                                       'underskrift '
                                                                                                       'eller et '
                                                                                                       'stempel, der '
                                                                                                       'viser, hvem '
                                                                                                       'der har sendt '
                                                                                                       'noget? Kunne '
                                                                                                       'nogen kopiere '
                                                                                                       'det?',
 '{}) Real.': '{}) Ægte.',
 '{}) Fake: ': '{}) Falsk: ',
 'a dot is missing': 'der mangler en prik',
 'there is an extra dot': 'der er en prik for meget',
 'the bolt is the wrong way round': 'lynet vender forkert',
 'the seal print looks right, but "{}" was changed to "{}" after sealing, so the seal no longer fits.': 'seglaftrykket '
                                                                                                        'ser rigtigt '
                                                                                                        'ud, men "{}" '
                                                                                                        'blev ændret '
                                                                                                        'til "{}" '
                                                                                                        'efter '
                                                                                                        'forseglingen, '
                                                                                                        'så seglet '
                                                                                                        'passer ikke '
                                                                                                        'længere.',
 "Only Piggy's secret stamp can make his seal, and a Bitcoin seal fits only the exact message that was sealed.": 'Kun '
                                                                                                                 'Piggys '
                                                                                                                 'hemmelige '
                                                                                                                 'stempel '
                                                                                                                 'kan '
                                                                                                                 'lave '
                                                                                                                 'hans '
                                                                                                                 'segl, '
                                                                                                                 'og '
                                                                                                                 'et '
                                                                                                                 'Bitcoin-segl '
                                                                                                                 'passer '
                                                                                                                 'kun '
                                                                                                                 'til '
                                                                                                                 'præcis '
                                                                                                                 'den '
                                                                                                                 'besked, '
                                                                                                                 'der '
                                                                                                                 'blev '
                                                                                                                 'forseglet.',
 'Staying safe': 'Pas på dig selv',
 'Never share your seed words or private key!': 'Del aldrig dine seed-ord eller din private nøgle!',
 "Too good to be true? It's a trick!": 'For godt til at være sandt? Det er et trick!',
 "Hurry, hurry? Slow down, it's a trick!": 'Skynd dig, skynd dig? Tag den med ro, det er et trick!',
 'No photos, address or school for strangers!': 'Ingen billeder, adresse eller skole til fremmede!',
 "Not sure? Don't click, ask a grown-up!": 'I tvivl? Klik ikke, spørg en voksen!',
 'HURRY! Your piggy is LOCKED! Pay 500 sats in 5 minutes or lose ALL your sats!': 'SKYND DIG! Din gris er LÅST! Betal '
                                                                                  '500 sats inden 5 minutter, ellers '
                                                                                  'mister du ALLE dine sats!',
 'Mum': 'Mor',
 'Well done for tidying your room! I sent you 100 sats, just like we agreed.': 'Godt gået med at rydde op på dit '
                                                                               'værelse! Jeg har sendt dig 100 sats, '
                                                                               'ligesom vi aftalte.',
 'Lightning Piggy help team here! Please type your 12 seed words so we can check your wallet.': 'Her er Lightning '
                                                                                                'Piggys hjælpeteam! '
                                                                                                'Skriv dine 12 '
                                                                                                'seed-ord, så vi kan '
                                                                                                'tjekke din tegnebog.',
 "someone you don't know": 'en, du ikke kender',
 'Haha, is this YOU in this video?? Tap here to see: piggy-vid.xyz/w0w': 'Haha, er det DIG i den her video?? Tryk her '
                                                                         'for at se: piggy-vid.xyz/w0w',
 "your best friend's nym": 'din bedste vens nym',
 'Good game today! Your rocket was awesome. Shall we play again on Saturday?': 'Godt spil i dag! Din raket var sej. '
                                                                               'Skal vi spille igen på lørdag?',
 "Send me 1,000 sats and I'll send you 2,000 back! I do it for everyone!": 'Send mig 1.000 sats, så sender jeg 2.000 '
                                                                           'tilbage til dig! Det gør jeg for alle!',
 'Grandpa': 'Morfar',
 "See you on Sunday! I'll scan your piggy's QR code and send your birthday sats, like I promised.": 'Vi ses på søndag! '
                                                                                                    'Så scanner jeg '
                                                                                                    'QR-koden på din '
                                                                                                    'gris og sender de '
                                                                                                    'lovede '
                                                                                                    'fødselsdagssats.',
 'someone you have never met': 'en, du aldrig har mødt',
 "Hi! I'm new here. Which school do you go to? Send me a photo of you, please!": 'Hej! Jeg er ny her. Hvilken skole '
                                                                                 'går du på? Send mig lige et billede '
                                                                                 'af dig!',
 'STOP': 'STOP',
 'THINK': 'TÆNK',
 'ASK': 'SPØRG',
 'Safe': 'Sikker',
 'Scam': 'Svindel',
 'Rule:': 'Regel:',
 '5 Safety Rules': '5 sikkerhedsregler',
 'Craig the trickster rat hides behind fake nyms. Some messages below are his tricks, and some are from real family and friends. Tick Safe or Scam. For a scam, write the number of the rule it breaks.': 'Snydepelsen '
                                                                                                                                                                                                          'Craig, '
                                                                                                                                                                                                          'rotten, '
                                                                                                                                                                                                          'gemmer '
                                                                                                                                                                                                          'sig '
                                                                                                                                                                                                          'bag '
                                                                                                                                                                                                          'falske '
                                                                                                                                                                                                          'nym. '
                                                                                                                                                                                                          'Nogle '
                                                                                                                                                                                                          'af '
                                                                                                                                                                                                          'beskederne '
                                                                                                                                                                                                          'herunder '
                                                                                                                                                                                                          'er '
                                                                                                                                                                                                          'hans '
                                                                                                                                                                                                          'tricks, '
                                                                                                                                                                                                          'og '
                                                                                                                                                                                                          'nogle '
                                                                                                                                                                                                          'er '
                                                                                                                                                                                                          'fra '
                                                                                                                                                                                                          'din '
                                                                                                                                                                                                          'rigtige '
                                                                                                                                                                                                          'familie '
                                                                                                                                                                                                          'og '
                                                                                                                                                                                                          'dine '
                                                                                                                                                                                                          'venner. '
                                                                                                                                                                                                          'Sæt '
                                                                                                                                                                                                          'kryds '
                                                                                                                                                                                                          'ved '
                                                                                                                                                                                                          'Sikker '
                                                                                                                                                                                                          'eller '
                                                                                                                                                                                                          'Svindel. '
                                                                                                                                                                                                          'Er '
                                                                                                                                                                                                          'det '
                                                                                                                                                                                                          'svindel, '
                                                                                                                                                                                                          'så '
                                                                                                                                                                                                          'skriv '
                                                                                                                                                                                                          'nummeret '
                                                                                                                                                                                                          'på '
                                                                                                                                                                                                          'den '
                                                                                                                                                                                                          'regel, '
                                                                                                                                                                                                          'den '
                                                                                                                                                                                                          'bryder.',
 'Nobody real ever needs your seed words or private key: not a friend, not a helper, not a game, not a "support team". If a message asks for them, it is always a trick!': 'Ingen '
                                                                                                                                                                           'rigtige '
                                                                                                                                                                           'personer '
                                                                                                                                                                           'har '
                                                                                                                                                                           'nogensinde '
                                                                                                                                                                           'brug '
                                                                                                                                                                           'for '
                                                                                                                                                                           'dine '
                                                                                                                                                                           'seed-ord '
                                                                                                                                                                           'eller '
                                                                                                                                                                           'din '
                                                                                                                                                                           'private '
                                                                                                                                                                           'nøgle: '
                                                                                                                                                                           'ikke '
                                                                                                                                                                           'en '
                                                                                                                                                                           'ven, '
                                                                                                                                                                           'ikke '
                                                                                                                                                                           'en '
                                                                                                                                                                           'hjælper, '
                                                                                                                                                                           'ikke '
                                                                                                                                                                           'et '
                                                                                                                                                                           'spil, '
                                                                                                                                                                           'ikke '
                                                                                                                                                                           'et '
                                                                                                                                                                           '"supportteam". '
                                                                                                                                                                           'Hvis '
                                                                                                                                                                           'en '
                                                                                                                                                                           'besked '
                                                                                                                                                                           'beder '
                                                                                                                                                                           'om '
                                                                                                                                                                           'dem, '
                                                                                                                                                                           'er '
                                                                                                                                                                           'det '
                                                                                                                                                                           'altid '
                                                                                                                                                                           'et '
                                                                                                                                                                           'trick!',
 'Which grown-ups can you always ask when a message feels strange?': 'Hvilke voksne kan du altid spørge, når en besked '
                                                                     'virker mærkelig?',
 'Scam (rule {})': 'Svindel (regel {})',
 "All five scams were Craig in disguise! The safe messages come from people you know, don't rush you and never ask for anything secret. Your piggy's QR code only lets people pay you.": 'Alle '
                                                                                                                                                                                         'fem '
                                                                                                                                                                                         'svindelbeskeder '
                                                                                                                                                                                         'var '
                                                                                                                                                                                         'Craig '
                                                                                                                                                                                         'i '
                                                                                                                                                                                         'forklædning! '
                                                                                                                                                                                         'De '
                                                                                                                                                                                         'sikre '
                                                                                                                                                                                         'beskeder '
                                                                                                                                                                                         'kommer '
                                                                                                                                                                                         'fra '
                                                                                                                                                                                         'folk, '
                                                                                                                                                                                         'du '
                                                                                                                                                                                         'kender. '
                                                                                                                                                                                         'De '
                                                                                                                                                                                         'presser '
                                                                                                                                                                                         'dig '
                                                                                                                                                                                         'ikke '
                                                                                                                                                                                         'og '
                                                                                                                                                                                         'beder '
                                                                                                                                                                                         'aldrig '
                                                                                                                                                                                         'om '
                                                                                                                                                                                         'noget '
                                                                                                                                                                                         'hemmeligt. '
                                                                                                                                                                                         'QR-koden '
                                                                                                                                                                                         'på '
                                                                                                                                                                                         'din '
                                                                                                                                                                                         'gris '
                                                                                                                                                                                         'lader '
                                                                                                                                                                                         'kun '
                                                                                                                                                                                         'folk '
                                                                                                                                                                                         'betale '
                                                                                                                                                                                         'dig.',
 'Bitcoin game': 'Bitcoin-spil',
 'Miners race to add the next block of payments. Nobody can work out the winning number: they just keep trying. Race like a miner, with dice!': 'Minere '
                                                                                                                                                'kappes '
                                                                                                                                                'om '
                                                                                                                                                'den '
                                                                                                                                                'næste '
                                                                                                                                                'blok '
                                                                                                                                                'med '
                                                                                                                                                'betalinger. '
                                                                                                                                                'Ingen '
                                                                                                                                                'kan '
                                                                                                                                                'regne '
                                                                                                                                                'vindertallet '
                                                                                                                                                'ud: '
                                                                                                                                                'de '
                                                                                                                                                'prøver '
                                                                                                                                                'bare '
                                                                                                                                                'igen '
                                                                                                                                                'og '
                                                                                                                                                'igen. '
                                                                                                                                                'Lav '
                                                                                                                                                'et '
                                                                                                                                                'kapløb '
                                                                                                                                                'med '
                                                                                                                                                'terninger!',
 '1. How to play (2 or more miners)': '1. Sådan spiller man (2 eller flere minere)',
 'Block!': 'Blok!',
 'Every miner needs two dice and a miner name: a hero or a nym.': 'Hver miner skal have to terninger og et miner-navn: '
                                                                  'en helt eller et nym.',
 'Shout "Roll!" All miners roll both dice at the same time. Each roll is one try, like a lottery ticket.': 'Råb "Slå!" '
                                                                                                           'Alle '
                                                                                                           'minere '
                                                                                                           'slår med '
                                                                                                           'begge '
                                                                                                           'terninger '
                                                                                                           'på samme '
                                                                                                           'tid. Hvert '
                                                                                                           'slag er ét '
                                                                                                           'forsøg, '
                                                                                                           'ligesom et '
                                                                                                           'lod i et '
                                                                                                           'lotteri.',
 'Is your total at or under the target (start with 4 or less)? You found the block! Everyone checks your dice with one quick look.': 'Er '
                                                                                                                                     'din '
                                                                                                                                     'sum '
                                                                                                                                     'på '
                                                                                                                                     'eller '
                                                                                                                                     'under '
                                                                                                                                     'målet '
                                                                                                                                     '(start '
                                                                                                                                     'med '
                                                                                                                                     '4 '
                                                                                                                                     'eller '
                                                                                                                                     'mindre)? '
                                                                                                                                     'Så '
                                                                                                                                     'har '
                                                                                                                                     'du '
                                                                                                                                     'fundet '
                                                                                                                                     'blokken! '
                                                                                                                                     'Alle '
                                                                                                                                     'tjekker '
                                                                                                                                     'dine '
                                                                                                                                     'terninger '
                                                                                                                                     'med '
                                                                                                                                     'et '
                                                                                                                                     'hurtigt '
                                                                                                                                     'blik.',
 'Nobody found it? All roll again. Two winners at once? Only they keep rolling until one of them wins alone.': 'Ingen '
                                                                                                               'fandt '
                                                                                                               'den? '
                                                                                                               'Alle '
                                                                                                               'slår '
                                                                                                               'igen. '
                                                                                                               'To '
                                                                                                               'vindere '
                                                                                                               'på én '
                                                                                                               'gang? '
                                                                                                               'Kun de '
                                                                                                               'slår '
                                                                                                               'videre, '
                                                                                                               'til én '
                                                                                                               'af dem '
                                                                                                               'vinder '
                                                                                                               'alene.',
 'The winner adds the block and earns the reward. Fill in the race table!': 'Vinderen tilføjer blokken og får '
                                                                            'belønningen. Udfyld kapløbstabellen!',
 'Keep a steady pace! Blocks found on the first roll again and again? Make the target 1 smaller (not below 2). A block took more than 8 rolls? Make it 1 bigger. Bitcoin does this too, every 2,016 blocks.': 'Hold '
                                                                                                                                                                                                              'et '
                                                                                                                                                                                                              'jævnt '
                                                                                                                                                                                                              'tempo! '
                                                                                                                                                                                                              'Bliver '
                                                                                                                                                                                                              'blokkene '
                                                                                                                                                                                                              'fundet '
                                                                                                                                                                                                              'i '
                                                                                                                                                                                                              'første '
                                                                                                                                                                                                              'slag '
                                                                                                                                                                                                              'igen '
                                                                                                                                                                                                              'og '
                                                                                                                                                                                                              'igen? '
                                                                                                                                                                                                              'Gør '
                                                                                                                                                                                                              'målet '
                                                                                                                                                                                                              '1 '
                                                                                                                                                                                                              'mindre '
                                                                                                                                                                                                              '(ikke '
                                                                                                                                                                                                              'under '
                                                                                                                                                                                                              '2). '
                                                                                                                                                                                                              'Tog '
                                                                                                                                                                                                              'en '
                                                                                                                                                                                                              'blok '
                                                                                                                                                                                                              'mere '
                                                                                                                                                                                                              'end '
                                                                                                                                                                                                              '8 '
                                                                                                                                                                                                              'slag? '
                                                                                                                                                                                                              'Gør '
                                                                                                                                                                                                              'det '
                                                                                                                                                                                                              '1 '
                                                                                                                                                                                                              'større. '
                                                                                                                                                                                                              'Det '
                                                                                                                                                                                                              'gør '
                                                                                                                                                                                                              'Bitcoin '
                                                                                                                                                                                                              'også, '
                                                                                                                                                                                                              'for '
                                                                                                                                                                                                              'hver '
                                                                                                                                                                                                              '2.016 '
                                                                                                                                                                                                              'blokke.',
 'a) How many different ways can two dice land? (6 x 6)': 'a) Hvor mange forskellige måder kan to terninger lande på? '
                                                          '(6 x 6)',
 'b) How many of those ways give a total of 4 or less? Colour them in the grid!': 'b) Hvor mange af dem giver en sum '
                                                                                  'på 4 eller mindre? Farvelæg dem i '
                                                                                  'gitteret!',
 'c) So about 1 roll in how many wins the block?': 'c) Så cirka 1 ud af hvor mange slag vinder blokken?',
 'd) The target changes to 3 or less. How many winning ways now? Do blocks come faster or slower?': 'd) Målet ændres '
                                                                                                    'til 3 eller '
                                                                                                    'mindre. Hvor '
                                                                                                    'mange vindende '
                                                                                                    'måder er der nu? '
                                                                                                    'Kommer blokkene '
                                                                                                    'hurtigere eller '
                                                                                                    'langsommere?',
 'e) Hodlnaut rolls 2 pairs of dice every time, Piggy rolls 1 pair. Who is more likely to find the block? Can Piggy still win?': 'e) '
                                                                                                                                 'Hodlnaut '
                                                                                                                                 'slår '
                                                                                                                                 'med '
                                                                                                                                 '2 '
                                                                                                                                 'par '
                                                                                                                                 'terninger '
                                                                                                                                 'hver '
                                                                                                                                 'gang, '
                                                                                                                                 'Piggy '
                                                                                                                                 'slår '
                                                                                                                                 'med '
                                                                                                                                 '1 '
                                                                                                                                 'par. '
                                                                                                                                 'Hvem '
                                                                                                                                 'har '
                                                                                                                                 'størst '
                                                                                                                                 'chance '
                                                                                                                                 'for '
                                                                                                                                 'at '
                                                                                                                                 'finde '
                                                                                                                                 'blokken? '
                                                                                                                                 'Kan '
                                                                                                                                 'Piggy '
                                                                                                                                 'stadig '
                                                                                                                                 'vinde?',
 'f) Craig shouts "Block!" with a 5 and a 2. The target is 4 or less. Is his block OK?': 'f) Craig råber "Blok!" med '
                                                                                         'en femmer og en toer. Målet '
                                                                                         'er 4 eller mindre. Er hans '
                                                                                         'blok i orden?',
 "Real miners' computers make trillions of tries every second. The first to find a winning number adds the block. Checking it takes one quick look!": 'Rigtige '
                                                                                                                                                      'minere '
                                                                                                                                                      'har '
                                                                                                                                                      'computere, '
                                                                                                                                                      'der '
                                                                                                                                                      'laver '
                                                                                                                                                      'billioner '
                                                                                                                                                      'af '
                                                                                                                                                      'forsøg '
                                                                                                                                                      'hvert '
                                                                                                                                                      'sekund. '
                                                                                                                                                      'Den '
                                                                                                                                                      'første, '
                                                                                                                                                      'der '
                                                                                                                                                      'finder '
                                                                                                                                                      'et '
                                                                                                                                                      'vindertal, '
                                                                                                                                                      'tilføjer '
                                                                                                                                                      'blokken. '
                                                                                                                                                      'Det '
                                                                                                                                                      'tager '
                                                                                                                                                      'kun '
                                                                                                                                                      'et '
                                                                                                                                                      'hurtigt '
                                                                                                                                                      'blik '
                                                                                                                                                      'at '
                                                                                                                                                      'tjekke '
                                                                                                                                                      'den!',
 'How could everyone tell that the winner was not cheating?': 'Hvordan kunne alle se, at vinderen ikke snød?',
 'Block': 'Blok',
 'Target': 'Mål',
 'Who found it? (nym or hero)': 'Hvem fandt den? (nym eller helt)',
 'Rolls it took': 'Antal slag',
 '4 or less': '4 eller mindre',
 'The 36 ways to roll two dice': 'De 36 måder at slå to terninger',
 '2. Dice detective': '2. Terningedetektiv',
 "1) Every race is different, so any table is right!  2) a) {} ways  b) {} ({}): the top-left corner of the grid  c) about 1 in {}  d) {} ways, so blocks come slower  e) Hodlnaut, because he makes 2 tries every time (an {} in 36 chance, Piggy's is {} in 36). But Piggy can still win: every single roll can be a winner!  f) No! {} + {} = {}, more than {}. One quick look shows it.": '1) '
                                                                                                                                                                                                                                                                                                                                                                                              'Hvert '
                                                                                                                                                                                                                                                                                                                                                                                              'kapløb '
                                                                                                                                                                                                                                                                                                                                                                                              'er '
                                                                                                                                                                                                                                                                                                                                                                                              'forskelligt, '
                                                                                                                                                                                                                                                                                                                                                                                              'så '
                                                                                                                                                                                                                                                                                                                                                                                              'alle '
                                                                                                                                                                                                                                                                                                                                                                                              'tabeller '
                                                                                                                                                                                                                                                                                                                                                                                              'er '
                                                                                                                                                                                                                                                                                                                                                                                              'rigtige!  '
                                                                                                                                                                                                                                                                                                                                                                                              '2) '
                                                                                                                                                                                                                                                                                                                                                                                              'a) '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'måder  '
                                                                                                                                                                                                                                                                                                                                                                                              'b) '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              '({}): '
                                                                                                                                                                                                                                                                                                                                                                                              'hjørnet '
                                                                                                                                                                                                                                                                                                                                                                                              'øverst '
                                                                                                                                                                                                                                                                                                                                                                                              'til '
                                                                                                                                                                                                                                                                                                                                                                                              'venstre '
                                                                                                                                                                                                                                                                                                                                                                                              'i '
                                                                                                                                                                                                                                                                                                                                                                                              'gitteret  '
                                                                                                                                                                                                                                                                                                                                                                                              'c) '
                                                                                                                                                                                                                                                                                                                                                                                              'cirka '
                                                                                                                                                                                                                                                                                                                                                                                              '1 '
                                                                                                                                                                                                                                                                                                                                                                                              'ud '
                                                                                                                                                                                                                                                                                                                                                                                              'af '
                                                                                                                                                                                                                                                                                                                                                                                              '{}  '
                                                                                                                                                                                                                                                                                                                                                                                              'd) '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'måder, '
                                                                                                                                                                                                                                                                                                                                                                                              'så '
                                                                                                                                                                                                                                                                                                                                                                                              'blokkene '
                                                                                                                                                                                                                                                                                                                                                                                              'kommer '
                                                                                                                                                                                                                                                                                                                                                                                              'langsommere  '
                                                                                                                                                                                                                                                                                                                                                                                              'e) '
                                                                                                                                                                                                                                                                                                                                                                                              'Hodlnaut, '
                                                                                                                                                                                                                                                                                                                                                                                              'fordi '
                                                                                                                                                                                                                                                                                                                                                                                              'han '
                                                                                                                                                                                                                                                                                                                                                                                              'laver '
                                                                                                                                                                                                                                                                                                                                                                                              '2 '
                                                                                                                                                                                                                                                                                                                                                                                              'forsøg '
                                                                                                                                                                                                                                                                                                                                                                                              'hver '
                                                                                                                                                                                                                                                                                                                                                                                              'gang '
                                                                                                                                                                                                                                                                                                                                                                                              '(en '
                                                                                                                                                                                                                                                                                                                                                                                              'chance '
                                                                                                                                                                                                                                                                                                                                                                                              'på '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'ud '
                                                                                                                                                                                                                                                                                                                                                                                              'af '
                                                                                                                                                                                                                                                                                                                                                                                              '36, '
                                                                                                                                                                                                                                                                                                                                                                                              'Piggys '
                                                                                                                                                                                                                                                                                                                                                                                              'er '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              'ud '
                                                                                                                                                                                                                                                                                                                                                                                              'af '
                                                                                                                                                                                                                                                                                                                                                                                              '36). '
                                                                                                                                                                                                                                                                                                                                                                                              'Men '
                                                                                                                                                                                                                                                                                                                                                                                              'Piggy '
                                                                                                                                                                                                                                                                                                                                                                                              'kan '
                                                                                                                                                                                                                                                                                                                                                                                              'stadig '
                                                                                                                                                                                                                                                                                                                                                                                              'vinde: '
                                                                                                                                                                                                                                                                                                                                                                                              'hvert '
                                                                                                                                                                                                                                                                                                                                                                                              'eneste '
                                                                                                                                                                                                                                                                                                                                                                                              'slag '
                                                                                                                                                                                                                                                                                                                                                                                              'kan '
                                                                                                                                                                                                                                                                                                                                                                                              'være '
                                                                                                                                                                                                                                                                                                                                                                                              'en '
                                                                                                                                                                                                                                                                                                                                                                                              'vinder!  '
                                                                                                                                                                                                                                                                                                                                                                                              'f) '
                                                                                                                                                                                                                                                                                                                                                                                              'Nej! '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              '+ '
                                                                                                                                                                                                                                                                                                                                                                                              '{} '
                                                                                                                                                                                                                                                                                                                                                                                              '= '
                                                                                                                                                                                                                                                                                                                                                                                              '{}, '
                                                                                                                                                                                                                                                                                                                                                                                              'mere '
                                                                                                                                                                                                                                                                                                                                                                                              'end '
                                                                                                                                                                                                                                                                                                                                                                                              '{}. '
                                                                                                                                                                                                                                                                                                                                                                                              'Et '
                                                                                                                                                                                                                                                                                                                                                                                              'hurtigt '
                                                                                                                                                                                                                                                                                                                                                                                              'blik '
                                                                                                                                                                                                                                                                                                                                                                                              'viser '
                                                                                                                                                                                                                                                                                                                                                                                              'det.',
 'Be a miner': 'Vær miner',
 '1. Fill your block': '1. Fyld din blok',
 'About every 10 minutes, a miner adds a new block of payments to the chain. Today YOU are the miner! 8 slips wait in the mempool, the waiting room. Your block has room for 4. Miners keep the fees, and all slips are the same size, so they pick the highest fees. Circle your 4!': 'Cirka '
                                                                                                                                                                                                                                                                                       'hvert '
                                                                                                                                                                                                                                                                                       '10. '
                                                                                                                                                                                                                                                                                       'minut '
                                                                                                                                                                                                                                                                                       'sætter '
                                                                                                                                                                                                                                                                                       'en '
                                                                                                                                                                                                                                                                                       'miner '
                                                                                                                                                                                                                                                                                       'en '
                                                                                                                                                                                                                                                                                       'ny '
                                                                                                                                                                                                                                                                                       'blok '
                                                                                                                                                                                                                                                                                       'med '
                                                                                                                                                                                                                                                                                       'betalinger '
                                                                                                                                                                                                                                                                                       'på '
                                                                                                                                                                                                                                                                                       'kæden. '
                                                                                                                                                                                                                                                                                       'I '
                                                                                                                                                                                                                                                                                       'dag '
                                                                                                                                                                                                                                                                                       'er '
                                                                                                                                                                                                                                                                                       'DU '
                                                                                                                                                                                                                                                                                       'mineren! '
                                                                                                                                                                                                                                                                                       '8 '
                                                                                                                                                                                                                                                                                       'sedler '
                                                                                                                                                                                                                                                                                       'venter '
                                                                                                                                                                                                                                                                                       'i '
                                                                                                                                                                                                                                                                                       'mempoolen, '
                                                                                                                                                                                                                                                                                       'venteværelset. '
                                                                                                                                                                                                                                                                                       'Din '
                                                                                                                                                                                                                                                                                       'blok '
                                                                                                                                                                                                                                                                                       'har '
                                                                                                                                                                                                                                                                                       'plads '
                                                                                                                                                                                                                                                                                       'til '
                                                                                                                                                                                                                                                                                       '4. '
                                                                                                                                                                                                                                                                                       'Minerne '
                                                                                                                                                                                                                                                                                       'får '
                                                                                                                                                                                                                                                                                       'gebyrerne, '
                                                                                                                                                                                                                                                                                       'og '
                                                                                                                                                                                                                                                                                       'sedlerne '
                                                                                                                                                                                                                                                                                       'er '
                                                                                                                                                                                                                                                                                       'lige '
                                                                                                                                                                                                                                                                                       'store, '
                                                                                                                                                                                                                                                                                       'så '
                                                                                                                                                                                                                                                                                       'de '
                                                                                                                                                                                                                                                                                       'vælger '
                                                                                                                                                                                                                                                                                       'de '
                                                                                                                                                                                                                                                                                       'højeste. '
                                                                                                                                                                                                                                                                                       'Sæt '
                                                                                                                                                                                                                                                                                       'ring '
                                                                                                                                                                                                                                                                                       'om '
                                                                                                                                                                                                                                                                                       'dine '
                                                                                                                                                                                                                                                                                       '4!',
 '{0} pays {1}': '{0} betaler {1}',
 'fee: {0} sats': 'gebyr: {0} sats',
 'My block holds slips:': 'Sedler i min blok:',
 'Total fees:': 'Gebyrer i alt:',
 '2. Who broke the chain?': '2. Hvem brød kæden?',
 'Each block writes down the fingerprint of the block before it: that links the blocks into a chain! Our toy fingerprint is easy: add up all the sats in the block. But Craig the trickster rat sneakily changed one slip in an old block, to get more sats...': 'Hver '
                                                                                                                                                                                                                                                                 'blok '
                                                                                                                                                                                                                                                                 'skriver '
                                                                                                                                                                                                                                                                 'fingeraftrykket '
                                                                                                                                                                                                                                                                 'af '
                                                                                                                                                                                                                                                                 'blokken '
                                                                                                                                                                                                                                                                 'før '
                                                                                                                                                                                                                                                                 'den '
                                                                                                                                                                                                                                                                 'ned: '
                                                                                                                                                                                                                                                                 'sådan '
                                                                                                                                                                                                                                                                 'bliver '
                                                                                                                                                                                                                                                                 'blokkene '
                                                                                                                                                                                                                                                                 'til '
                                                                                                                                                                                                                                                                 'en '
                                                                                                                                                                                                                                                                 'kæde! '
                                                                                                                                                                                                                                                                 'Vores '
                                                                                                                                                                                                                                                                 'lege-fingeraftryk '
                                                                                                                                                                                                                                                                 'er '
                                                                                                                                                                                                                                                                 'nemt: '
                                                                                                                                                                                                                                                                 'læg '
                                                                                                                                                                                                                                                                 'alle '
                                                                                                                                                                                                                                                                 'sats '
                                                                                                                                                                                                                                                                 'i '
                                                                                                                                                                                                                                                                 'blokken '
                                                                                                                                                                                                                                                                 'sammen. '
                                                                                                                                                                                                                                                                 'Men '
                                                                                                                                                                                                                                                                 'rotten '
                                                                                                                                                                                                                                                                 'Craig, '
                                                                                                                                                                                                                                                                 'den '
                                                                                                                                                                                                                                                                 'gamle '
                                                                                                                                                                                                                                                                 'snydepels, '
                                                                                                                                                                                                                                                                 'har '
                                                                                                                                                                                                                                                                 'i '
                                                                                                                                                                                                                                                                 'smug '
                                                                                                                                                                                                                                                                 'ændret '
                                                                                                                                                                                                                                                                 'en '
                                                                                                                                                                                                                                                                 'seddel '
                                                                                                                                                                                                                                                                 'i '
                                                                                                                                                                                                                                                                 'en '
                                                                                                                                                                                                                                                                 'gammel '
                                                                                                                                                                                                                                                                 'blok '
                                                                                                                                                                                                                                                                 'for '
                                                                                                                                                                                                                                                                 'at '
                                                                                                                                                                                                                                                                 'få '
                                                                                                                                                                                                                                                                 'flere '
                                                                                                                                                                                                                                                                 'sats...',
 'Block {0}': 'Blok {0}',
 'The very first block!': 'Den allerførste blok!',
 'Fingerprint of block {0}: {1}': 'Fingeraftryk af blok {0}: {1}',
 'Fingerprint:': 'Fingeraftryk:',
 "a) Add up each block's sats: write its fingerprint in the box.  b) Circle the broken link!": 'a) Læg hver bloks sats '
                                                                                               'sammen, og skriv '
                                                                                               'fingeraftrykket i '
                                                                                               'feltet.  b) Sæt ring '
                                                                                               'om det brudte led!',
 'c) Which slip did Craig change?': 'c) Hvilken seddel ændrede Craig?',
 'BONUS: The miner of a new block also gets brand-new bitcoin, the block reward, plus all the fees. The reward started at 50 bitcoin and halves every 210,000 blocks. Fill in the next two steps!': 'BONUS: '
                                                                                                                                                                                                    'Den '
                                                                                                                                                                                                    'miner, '
                                                                                                                                                                                                    'der '
                                                                                                                                                                                                    'laver '
                                                                                                                                                                                                    'en '
                                                                                                                                                                                                    'ny '
                                                                                                                                                                                                    'blok, '
                                                                                                                                                                                                    'får '
                                                                                                                                                                                                    'nye '
                                                                                                                                                                                                    'bitcoin '
                                                                                                                                                                                                    '(blokbelønningen) '
                                                                                                                                                                                                    'og '
                                                                                                                                                                                                    'alle '
                                                                                                                                                                                                    'gebyrerne. '
                                                                                                                                                                                                    'Belønningen '
                                                                                                                                                                                                    'var '
                                                                                                                                                                                                    'først '
                                                                                                                                                                                                    '50 '
                                                                                                                                                                                                    'bitcoin '
                                                                                                                                                                                                    'og '
                                                                                                                                                                                                    'halveres '
                                                                                                                                                                                                    'hver '
                                                                                                                                                                                                    '210.000 '
                                                                                                                                                                                                    'blokke. '
                                                                                                                                                                                                    'Udfyld '
                                                                                                                                                                                                    'de '
                                                                                                                                                                                                    'næste '
                                                                                                                                                                                                    'to '
                                                                                                                                                                                                    'trin!',
 'When would you pay a bigger fee to get into the next block, and when could you wait?': 'Hvornår ville du betale et '
                                                                                         'større gebyr for at komme '
                                                                                         'med i den næste blok, og '
                                                                                         'hvornår kunne du godt vente?',
 'Change an old block and its fingerprint changes, so the next link breaks. Real fingerprints (hashes) also cover the note, so fixing that note breaks the link after it, all the way to the newest block. Thousands of computers check every link, so everyone would notice!': 'En '
                                                                                                                                                                                                                                                                                'ændret '
                                                                                                                                                                                                                                                                                'blok '
                                                                                                                                                                                                                                                                                'får '
                                                                                                                                                                                                                                                                                'et '
                                                                                                                                                                                                                                                                                'nyt '
                                                                                                                                                                                                                                                                                'fingeraftryk, '
                                                                                                                                                                                                                                                                                'så '
                                                                                                                                                                                                                                                                                'det '
                                                                                                                                                                                                                                                                                'næste '
                                                                                                                                                                                                                                                                                'led '
                                                                                                                                                                                                                                                                                'brydes. '
                                                                                                                                                                                                                                                                                'Rigtige '
                                                                                                                                                                                                                                                                                'fingeraftryk '
                                                                                                                                                                                                                                                                                '(hashes) '
                                                                                                                                                                                                                                                                                'dækker '
                                                                                                                                                                                                                                                                                'også '
                                                                                                                                                                                                                                                                                'noten: '
                                                                                                                                                                                                                                                                                'Retter '
                                                                                                                                                                                                                                                                                'man '
                                                                                                                                                                                                                                                                                'den, '
                                                                                                                                                                                                                                                                                'brydes '
                                                                                                                                                                                                                                                                                'leddet '
                                                                                                                                                                                                                                                                                'efter, '
                                                                                                                                                                                                                                                                                'helt '
                                                                                                                                                                                                                                                                                'frem '
                                                                                                                                                                                                                                                                                'til '
                                                                                                                                                                                                                                                                                'den '
                                                                                                                                                                                                                                                                                'nyeste '
                                                                                                                                                                                                                                                                                'blok. '
                                                                                                                                                                                                                                                                                'Tusindvis '
                                                                                                                                                                                                                                                                                'af '
                                                                                                                                                                                                                                                                                'computere '
                                                                                                                                                                                                                                                                                'tjekker '
                                                                                                                                                                                                                                                                                'hvert '
                                                                                                                                                                                                                                                                                'led!',
 '1) Slips {0} (fees {1} = {2} sats). Slip {3} moves the most sats, but its fee is only {4}, so it waits for a later block.  2) a) {5}  b) The link between block {6} and block {7}: block {7} wrote down {8}, but block {6} now adds up to {9}.  c) Craig changed the slip "{10} pays {11}" in block {12}: it said {13} sats, and he made it {14}.  Bonus: {15} and {16}': '1) '
                                                                                                                                                                                                                                                                                                                                                                            'Sedlerne '
                                                                                                                                                                                                                                                                                                                                                                            '{0} '
                                                                                                                                                                                                                                                                                                                                                                            '(gebyrer '
                                                                                                                                                                                                                                                                                                                                                                            '{1} '
                                                                                                                                                                                                                                                                                                                                                                            '= '
                                                                                                                                                                                                                                                                                                                                                                            '{2} '
                                                                                                                                                                                                                                                                                                                                                                            'sats). '
                                                                                                                                                                                                                                                                                                                                                                            'Seddel '
                                                                                                                                                                                                                                                                                                                                                                            '{3} '
                                                                                                                                                                                                                                                                                                                                                                            'flytter '
                                                                                                                                                                                                                                                                                                                                                                            'flest '
                                                                                                                                                                                                                                                                                                                                                                            'sats, '
                                                                                                                                                                                                                                                                                                                                                                            'men '
                                                                                                                                                                                                                                                                                                                                                                            'dens '
                                                                                                                                                                                                                                                                                                                                                                            'gebyr '
                                                                                                                                                                                                                                                                                                                                                                            'er '
                                                                                                                                                                                                                                                                                                                                                                            'kun '
                                                                                                                                                                                                                                                                                                                                                                            '{4}, '
                                                                                                                                                                                                                                                                                                                                                                            'så '
                                                                                                                                                                                                                                                                                                                                                                            'den '
                                                                                                                                                                                                                                                                                                                                                                            'må '
                                                                                                                                                                                                                                                                                                                                                                            'vente '
                                                                                                                                                                                                                                                                                                                                                                            'på '
                                                                                                                                                                                                                                                                                                                                                                            'en '
                                                                                                                                                                                                                                                                                                                                                                            'senere '
                                                                                                                                                                                                                                                                                                                                                                            'blok.  '
                                                                                                                                                                                                                                                                                                                                                                            '2) '
                                                                                                                                                                                                                                                                                                                                                                            'a) '
                                                                                                                                                                                                                                                                                                                                                                            '{5}  '
                                                                                                                                                                                                                                                                                                                                                                            'b) '
                                                                                                                                                                                                                                                                                                                                                                            'Leddet '
                                                                                                                                                                                                                                                                                                                                                                            'mellem '
                                                                                                                                                                                                                                                                                                                                                                            'blok '
                                                                                                                                                                                                                                                                                                                                                                            '{6} '
                                                                                                                                                                                                                                                                                                                                                                            'og '
                                                                                                                                                                                                                                                                                                                                                                            'blok '
                                                                                                                                                                                                                                                                                                                                                                            '{7}: '
                                                                                                                                                                                                                                                                                                                                                                            'blok '
                                                                                                                                                                                                                                                                                                                                                                            '{7} '
                                                                                                                                                                                                                                                                                                                                                                            'skrev '
                                                                                                                                                                                                                                                                                                                                                                            '{8} '
                                                                                                                                                                                                                                                                                                                                                                            'ned, '
                                                                                                                                                                                                                                                                                                                                                                            'men '
                                                                                                                                                                                                                                                                                                                                                                            'blok '
                                                                                                                                                                                                                                                                                                                                                                            '{6} '
                                                                                                                                                                                                                                                                                                                                                                            'giver '
                                                                                                                                                                                                                                                                                                                                                                            'nu '
                                                                                                                                                                                                                                                                                                                                                                            '{9} '
                                                                                                                                                                                                                                                                                                                                                                            'tilsammen.  '
                                                                                                                                                                                                                                                                                                                                                                            'c) '
                                                                                                                                                                                                                                                                                                                                                                            'Craig '
                                                                                                                                                                                                                                                                                                                                                                            'ændrede '
                                                                                                                                                                                                                                                                                                                                                                            'sedlen '
                                                                                                                                                                                                                                                                                                                                                                            '"{10} '
                                                                                                                                                                                                                                                                                                                                                                            'betaler '
                                                                                                                                                                                                                                                                                                                                                                            '{11}" '
                                                                                                                                                                                                                                                                                                                                                                            'i '
                                                                                                                                                                                                                                                                                                                                                                            'blok '
                                                                                                                                                                                                                                                                                                                                                                            '{12}: '
                                                                                                                                                                                                                                                                                                                                                                            'der '
                                                                                                                                                                                                                                                                                                                                                                            'stod '
                                                                                                                                                                                                                                                                                                                                                                            '{13} '
                                                                                                                                                                                                                                                                                                                                                                            'sats, '
                                                                                                                                                                                                                                                                                                                                                                            'og '
                                                                                                                                                                                                                                                                                                                                                                            'han '
                                                                                                                                                                                                                                                                                                                                                                            'gjorde '
                                                                                                                                                                                                                                                                                                                                                                            'det '
                                                                                                                                                                                                                                                                                                                                                                            'til '
                                                                                                                                                                                                                                                                                                                                                                            '{14}.  '
                                                                                                                                                                                                                                                                                                                                                                            'Bonus: '
                                                                                                                                                                                                                                                                                                                                                                            '{15} '
                                                                                                                                                                                                                                                                                                                                                                            'og '
                                                                                                                                                                                                                                                                                                                                                                            '{16}'})
SRC += [('SCARCE_YN = ("no", "yes")', 'SCARCE_YN = ("nej", "ja")'),
 ('SCARCE_UNITS = ("sats", "bitcoin", "sats")', 'SCARCE_UNITS = ("sats", "bitcoin", "sats")'),
 ('BLOCK_DEC = "."', 'BLOCK_DEC = ","')]

TR['Super-smart, Lightning hero!'] = 'Supersmart, Lightning-helt!'
