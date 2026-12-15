from pathlib import Path
import sqlite3
from cards.card_info import Rarity
from typing import TypedDict

# create db file if it doesn't exist
db_file = Path("db") / "users.db"
if not db_file.exists():
    db_file.touch(exist_ok=True)

conn = sqlite3.connect("db/users.db")
conn.row_factory = sqlite3.Row

# run schema to create required tables
schema_path = Path("db") / "schema.sql"
with open(schema_path, "rt") as schema:
    conn.executescript(schema.read())

def close_db_connection() -> None:
    conn.close()

def create_user(uid: int) -> None:
    """
    Create a new user record in the database
    """
    with conn:
        conn.execute(
            """
            INSERT INTO users(id)
            VALUES(?)
            """,
            (uid,)
        )

def get_all_existing_ids() -> list[int]:
    """
    Return a list with all ids of users who have records in the database
    """
    with conn:
        users = conn.execute(
            """
            SELECT id FROM users
            """
        ).fetchall()
    return [row['id'] for row in users]

def incr_user_msgs(uid: int) -> bool:
    """
    Increment messages_sent for a given user.
    Return True if the user is to be given a new pack, False otherwise
    """
    with conn:
        user = conn.execute(
            """
            UPDATE users
            SET messages_sent = messages_sent + 1
            WHERE id = ?
            RETURNING messages_sent
            """,
            (uid,),
        ).fetchone()

    if user is None:
        return False

    # new pack every 30 messages
    return user['messages_sent'] % 30 == 0

def get_amount_packs(uid: int) -> int:
    """
    Return the amount of packs a user has
    """
    with conn:
        row = conn.execute(
            """
            SELECT packs FROM users
            WHERE id = ?
            """,
            (uid,)
        ).fetchone()

    return row['packs']

def give_pack(uid: int) -> None:
    """
    Give a user a new pack
    """
    with conn:
        conn.execute(
            """
            UPDATE users
            SET packs = packs + 1
            WHERE id = ?
            """,
            (uid,)
        )

def consume_pack(uid: int) -> None:
    """
    Decrease the amount of packs a user has by one
    """
    with conn:
        conn.execute(
            """
            UPDATE users
            SET packs = packs - 1
            WHERE id = ?
            """,
            (uid,)
        )

def grant_card(uid: int, card_id: str, rarity: Rarity) -> None:
    """
    Grant a user a card
    """
    with conn:
        conn.execute(
            """
            INSERT INTO users_cards(user_id, card_id, rarity)
            VALUES(?, ?, ?)
            ON CONFLICT (user_id, card_id, rarity) DO
            UPDATE SET amount = amount + 1
            """,
            (uid, card_id, rarity.name)
        )

class InventoryEntry(TypedDict):
    id: str
    amount: int
    rarity: Rarity

def get_user_cards(uid: int) -> list[InventoryEntry]:
    with conn:
        cards = conn.execute(
            """
            SELECT card_id, amount, rarity FROM users_cards
            WHERE user_id = ?
            """,
            (uid,)
        ).fetchall()
    cards_list = []
    if cards is None:
        return cards_list

    for card in cards:
        cards_list.append({
            "id": card['card_id'],
            "amount": card['amount'],
            "rarity": Rarity(card['rarity'])
        })
    return cards_list