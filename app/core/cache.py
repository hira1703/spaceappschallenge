from cachetools import TTLCache
cache = TTLCache(maxsize=500, ttl=21600)
