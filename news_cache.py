import time, hashlib

TTL = 1800
_cache = {}

def _id(title, url):
    return hashlib.sha1(f"{title}{url}".encode()).hexdigest()

def is_new(news):
    now = time.time()
    nid = _id(news["title"], news["url"])

    for k in list(_cache.keys()):
        if now - _cache[k] > TTL:
            del _cache[k]

    if nid in _cache:
        return False

    _cache[nid] = now
    return True
