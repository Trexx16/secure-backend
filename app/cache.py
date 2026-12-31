import time

TTL_SECONDS = 300  # entries expire after 5 minutes
_store = {}


def get_cached(key):
    item = _store.get(key)
    if item and time.monotonic() < item[0]:
        return item[1]
    _store.pop(key, None)
    return None


def set_cached(key, value):
    _store[key] = (time.monotonic() + TTL_SECONDS, value)