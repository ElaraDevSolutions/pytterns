STRATEGIES = {}
CHAINS = {}
OBSERVERS = {}

def strategy(grouper):
    def decorator(cls):
        if grouper not in STRATEGIES:
            STRATEGIES[grouper] = []
        STRATEGIES[grouper].append(cls())
        return cls
    return decorator

def chain(grouper, order):
    def decorator(cls):
        if grouper not in CHAINS:
            CHAINS[grouper] = []
        CHAINS[grouper].append((order, cls()))
        CHAINS[grouper].sort(key=lambda x: x[0])
        return cls
    return decorator


def observer(event):
    """Decorator to register functions or classes as observers for an event name.

    Usage:
        @observer('my_event')
        def listener(payload):
            ...

        @observer('my_event')
        class Listener:
            def update(self, payload):
                ...
    """
    def decorator(callable_or_cls):
        if event not in OBSERVERS:
            OBSERVERS[event] = []
        # If it's a class, instantiate it; otherwise register the callable directly
        if isinstance(callable_or_cls, type):
            OBSERVERS[event].append(callable_or_cls())
        else:
            OBSERVERS[event].append(callable_or_cls)
        return callable_or_cls
    return decorator