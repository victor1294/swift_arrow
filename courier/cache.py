from collections import OrderedDict


MAX_CACHING_SIZE = 10

_cached=  OrderedDict()

def get(key):
    # ans from tray

    if key not in _cached:
        return None

    value = _cached.pop()


    _cached[key] = value


    return value


def add(key, values):
    # add ans to tray

    if key in _cached:

        value = _cached.pop()
        
        
        _cached[key] = value


        if len(_cached) > MAX_CACHING_SIZE:
            _cached.popitem(last=False)

def clear():
    # clear the whole tray

    _cached.clear()


def remove(key):

    # remove item from tray

    _cached.pop(key, None)


