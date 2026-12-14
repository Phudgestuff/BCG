CREATE TABLE IF NOT EXISTS users(
    id              INTEGER PRIMARY KEY,
    messages_sent   INTEGER NOT NULL DEFAULT 0,
    packs           INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS users_cards (
    user_id TEXT        NOT NULL,
    card_id TEXT        NOT NULL,
    amount  INTEGER     NOT NULL DEFAULT 1,

    rarity  TEXT        CHECK( rarity IN (
        'COMMON',
        'UNCOMMON',
        'RARE',
        'ULTRA_RARE',
        'LEGENDARY',
        'MYTHIC'
    )) NOT NULL,

    PRIMARY KEY (user_id, card_id, rarity) UNIQUE,
    FOREIGN KEY(user_id) REFERENCES users(id)
);