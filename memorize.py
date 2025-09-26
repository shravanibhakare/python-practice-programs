from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Manual memoization
def memoize(func):
    cache = {}
    def memoized(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return memoized
    
print(fibonacci(34))
