CREATE TABLE IF NOT EXISTS users(
    id TEXT PRIMARY KEY
);

CREATE TABLE IF NOT EXISTS users_cards (
    user_id TEXT,
    card_id INTEGER NOT NULL,
    item_id INTEGER NOT NULL,

    rarity  TEXT CHECK( rarity IN (
        'COMMON',
        'UNCOMMON',
        'RARE',
        'ULTRA RARE',
        'LEGENDARY',
        'MYTHIC'
    )) NOT NULL,

    FOREIGN KEY(id) REFERENCES users(id)
)