from db.db import get_all_existing_ids

ids_list = get_all_existing_ids()

def user_exists(id: int) -> bool:
    return id in ids_list

def add_id(id: int):
    ids_list.append(id)