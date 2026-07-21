from collections import OrderedDict

MAX_CACHE = 100

cache = OrderedDict()


def get_cache(prompt):
    if prompt in cache:
        cache.move_to_end(prompt)
        return cache[prompt]
    return None


def save_cache(prompt, response):
    cache[prompt] = response
    cache.move_to_end(prompt)

    if len(cache) > MAX_CACHE:
        cache.popitem(last=False)


def clear_cache():
    cache.clear()


def cache_size():
    return len(cache)