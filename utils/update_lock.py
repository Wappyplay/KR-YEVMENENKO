import time

_cache = {}
TTL = 2.5

def is_duplicate_update(update_id: int) -> bool:
    now = time.time()

    if update_id in _cache:
        if now - _cache[update_id] < TTL:
            return True

    _cache[update_id] = now
    return False