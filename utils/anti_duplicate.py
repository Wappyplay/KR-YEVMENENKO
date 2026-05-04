import time

_user_cache = {}
DELAY = 2.0

def is_duplicate(user_id: int, text: str) -> bool:
    now = time.time()
    key = (user_id, text)

    if key in _user_cache:
        if now - _user_cache[key] < DELAY:
            return True

    _user_cache[key] = now
    return False


def clear_user(user_id: int):
    global _user_cache
    _user_cache = {k: v for k, v in _user_cache.items() if k[0] != user_id}