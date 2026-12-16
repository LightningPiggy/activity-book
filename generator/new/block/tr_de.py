TR = {
    'Build a Block':
        'Bau einen Block',
    'Be a miner':
        'Sei ein Miner',
    '1. Fill your block':
        '1. Füll deinen Block',
    'About every 10 minutes, a miner adds a new block of payments to the chain. Today YOU are the miner! 8 slips wait in the mempool, the waiting room. Your block has room for 4. Miners keep the fees, and all slips are the same size, so they pick the highest fees. Circle your 4!':
        'Etwa alle 10 Minuten hängt ein Miner einen neuen Block an die Kette. Heute bist DU der Miner! 8 Zettel warten im Mempool, dem Wartezimmer. In deinen Block passen 4. Der Miner bekommt die Gebühren, und alle Zettel sind gleich groß, also nimmt er die höchsten. Kreise deine 4 ein!',
    '{0} pays {1}':
        '{0} zahlt {1}',
    '{0} sats':
        '{0} Sats',
    'fee: {0} sats':
        'Gebühr: {0} Sats',
    'My block holds slips:':
        'Zettel in meinem Block:',
    'Total fees:':
        'Gebühren gesamt:',
    '2. Who broke the chain?':
        '2. Wer hat die Kette zerbrochen?',
    'Each block writes down the fingerprint of the block before it: that links the blocks into a chain! Our toy fingerprint is easy: add up all the sats in the block. But Craig the trickster rat sneakily changed one slip in an old block, to get more sats...':
        'Jeder Block notiert den Fingerabdruck des Blocks davor: So entsteht eine Kette! Unser Spiel-Fingerabdruck ist einfach: Zähl alle Sats im Block zusammen. Aber Craig, die Schwindler-Ratte, hat heimlich einen Zettel in einem alten Block geändert...',
    'Block {0}':
        'Block {0}',
    'The very first block!':
        'Der allererste Block!',
    'Fingerprint of block {0}: {1}':
        'Fingerabdruck von Block {0}: {1}',
    'Fingerprint:':
        'Fingerabdruck:',
    "a) Add up each block's sats: write its fingerprint in the box.  b) Circle the broken link!":
        'a) Schreib in jedes Kästchen die Summe der Sats.  b) Kreise das kaputte Glied ein!',
    'c) Which slip did Craig change?':
        'c) Welchen Zettel hat Craig geändert?',
    'BONUS: The miner of a new block also gets brand-new bitcoin, the block reward, plus all the fees. The reward started at 50 bitcoin and halves every 210,000 blocks. Fill in the next two steps!':
        'BONUS: Der Miner bekommt auch neue Bitcoin und alle Gebühren. Die Blockbelohnung war erst 50 Bitcoin und halbiert sich alle 210.000 Blöcke. Füll die nächsten zwei Stufen aus!',
    'When would you pay a bigger fee to get into the next block, and when could you wait?':
        'Wann würdest du eine höhere Gebühr zahlen, und wann könntest du warten?',
    'Change an old block and its fingerprint changes, so the next link breaks. Real fingerprints (hashes) also cover the note, so fixing that note breaks the link after it, all the way to the newest block. Thousands of computers check every link, so everyone would notice!':
        'Ein geänderter Block hat einen neuen Fingerabdruck: Das nächste Glied zerbricht. Echte Fingerabdrücke (Hashes) zählen auch die Notiz mit. Bessert man sie aus, zerbricht das Glied danach, bis zum neuesten Block. Tausende Computer prüfen jedes Glied!',
    '1) Slips {0} (fees {1} = {2} sats). Slip {3} moves the most sats, but its fee is only {4}, so it waits for a later block.  2) a) {5}  b) The link between block {6} and block {7}: block {7} wrote down {8}, but block {6} now adds up to {9}.  c) Craig changed the slip "{10} pays {11}" in block {12}: it said {13} sats, and he made it {14}.  Bonus: {15} and {16}':
        '1) Zettel {0} (Gebühren {1} = {2} Sats). Zettel {3} bewegt die meisten Sats, aber seine Gebühr ist nur {4}, also wartet er auf einen späteren Block.  2) a) {5}  b) Das Glied zwischen Block {6} und Block {7}: Block {7} hat {8} notiert, aber Block {6} ergibt jetzt {9}.  c) Craig hat den Zettel „{10} zahlt {11}“ in Block {12} geändert: Da standen {13} Sats, und er hat {14} daraus gemacht.  Bonus: {15} und {16}',
}

SRC = [
    ('BLOCK_DEC = "."', 'BLOCK_DEC = ","'),
    ('BLOCK_SATS = "sats"', 'BLOCK_SATS = "Sats"'),
]
