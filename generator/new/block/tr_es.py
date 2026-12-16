TR = {
    'Build a Block':
        'Construye un bloque',
    'Be a miner':
        'Hazte minero',
    '1. Fill your block':
        '1. Llena tu bloque',
    'About every 10 minutes, a miner adds a new block of payments to the chain. Today YOU are the miner! 8 slips wait in the mempool, the waiting room. Your block has room for 4. Miners keep the fees, and all slips are the same size, so they pick the highest fees. Circle your 4!':
        'Más o menos cada 10 minutos, un minero añade a la cadena un bloque nuevo de pagos. ¡Hoy el minero eres TÚ! 8 papelitos esperan en la mempool, la sala de espera. En tu bloque solo caben 4. Las comisiones son para el minero y todos los papelitos ocupan lo mismo, así que elige las más altas. ¡Rodea tus 4!',
    '{0} pays {1}':
        '{0} paga a {1}',
    'fee: {0} sats':
        'comisión: {0} sats',
    'My block holds slips:':
        'Papelitos de mi bloque:',
    'Total fees:':
        'Comisiones:',
    '2. Who broke the chain?':
        '2. ¿Quién rompió la cadena?',
    'Each block writes down the fingerprint of the block before it: that links the blocks into a chain! Our toy fingerprint is easy: add up all the sats in the block. But Craig the trickster rat sneakily changed one slip in an old block, to get more sats...':
        'Cada bloque apunta la huella del bloque anterior: ¡así los bloques forman una cadena! Nuestra huella de juguete es fácil: suma todos los sats del bloque. Pero Craig, la rata tramposa, cambió a escondidas un papelito de un bloque antiguo para llevarse más sats...',
    'Block {0}':
        'Bloque {0}',
    'The very first block!':
        '¡El primer bloque de todos!',
    'Fingerprint of block {0}: {1}':
        'Huella del bloque {0}: {1}',
    'Fingerprint:':
        'Huella:',
    "a) Add up each block's sats: write its fingerprint in the box.  b) Circle the broken link!":
        'a) Suma los sats de cada bloque y escribe su huella en la casilla.  b) ¡Rodea el eslabón roto!',
    'c) Which slip did Craig change?':
        'c) ¿Qué papelito cambió Craig?',
    'BONUS: The miner of a new block also gets brand-new bitcoin, the block reward, plus all the fees. The reward started at 50 bitcoin and halves every 210,000 blocks. Fill in the next two steps!':
        'EXTRA: El minero también gana bitcoins nuevos y las comisiones. La recompensa empezó en 50 bitcoins y baja a la mitad cada 210.000 bloques. ¡Completa los dos escalones siguientes!',
    'When would you pay a bigger fee to get into the next block, and when could you wait?':
        '¿Cuándo pagarías una comisión más alta, y cuándo podrías esperar?',
    'Change an old block and its fingerprint changes, so the next link breaks. Real fingerprints (hashes) also cover the note, so fixing that note breaks the link after it, all the way to the newest block. Thousands of computers check every link, so everyone would notice!':
        'Si cambias un bloque antiguo, su huella cambia y el siguiente eslabón se rompe. Las huellas de verdad (los hashes) también incluyen la nota, así que arreglarla rompe el eslabón siguiente, y así hasta el bloque más nuevo. Miles de ordenadores revisan cada eslabón, ¡así que todos se darían cuenta!',
    '1) Slips {0} (fees {1} = {2} sats). Slip {3} moves the most sats, but its fee is only {4}, so it waits for a later block.  2) a) {5}  b) The link between block {6} and block {7}: block {7} wrote down {8}, but block {6} now adds up to {9}.  c) Craig changed the slip "{10} pays {11}" in block {12}: it said {13} sats, and he made it {14}.  Bonus: {15} and {16}':
        '1) Los papelitos {0} (comisiones {1} = {2} sats). El papelito {3} mueve más sats, pero su comisión es solo {4}, así que espera a un bloque posterior.  2) a) {5}  b) El eslabón entre el bloque {6} y el bloque {7}: el bloque {7} apuntó {8}, pero el bloque {6} ahora suma {9}.  c) Craig cambió el papelito “{10} paga a {11}” del bloque {12}: ponía {13} sats y él lo cambió a {14}.  Extra: {15} y {16}',
}

SRC = [
    ('BLOCK_DEC = "."', 'BLOCK_DEC = ","'),
]
