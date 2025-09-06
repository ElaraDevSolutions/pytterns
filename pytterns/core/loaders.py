import inspect
from pytterns.core.decorators import STRATEGIES, CHAINS, OBSERVERS, FACTORIES, COMMANDS
from pytterns.core.decorators import OBSERVERS

class StrategyLoader:
    def __init__(self, name):
        self.name = name
        if name not in STRATEGIES:
            raise ValueError(f"No strategy found for strategy: {name}")

    def __getattr__(self, filter_method):
        """Allows you to call any method as a filter"""
        def filter_strategy(*args, **kwargs):
            for strategy in STRATEGIES[self.name]:
                methods = [name for name, func in inspect.getmembers(strategy, predicate=inspect.ismethod)
                    if not name.startswith("__")]
                method = getattr(strategy, filter_method, None)
                if callable(method):
                    if len(methods) == 1:
                        return method(*args, **kwargs)
                    if method(*args, **kwargs):
                        return strategy
            raise ValueError(f"No strategy in '{self.name}' passed the '{filter_method}' filter")
        return filter_strategy

class ChainLoader:
    def __init__(self, name):
        self.name = name
        if name not in CHAINS:
            raise ValueError(f"No chain found for: {name}")
        # Gets the already ordered handlers
        self.handlers = [handler for _, handler in CHAINS[name]]

    def handle(self, *args, **kwargs):
        for handler in self.handlers:
            method = getattr(handler, "handle", None)
            if callable(method):
                method(*args, **kwargs)
            else:
                raise TypeError(f"Class '{handler.__class__.__name__}' does not have the 'handle' method.")


class ObserverLoader:
    def __init__(self, event):
        self.event = event
        if event not in OBSERVERS:
            raise ValueError(f"No observers registered for event: {event}")
        # store the callables/instances
        self.listeners = OBSERVERS[event]

    def notify(self, *args, **kwargs):
        """Call all listeners for the event. Collect results and exceptions.

        Returns a list of (success, result_or_exception) tuples where success is True
        when listener returned normally, False when it raised.
        """
        results = []
        for listener in self.listeners:
            try:
                # listener may be a callable or an object with update/notify
                if callable(listener):
                    res = listener(*args, **kwargs)
                else:
                    method = getattr(listener, "update", None) or getattr(listener, "notify", None)
                    if callable(method):
                        res = method(*args, **kwargs)
                    else:
                        raise TypeError(f"Observer '{listener.__class__.__name__}' has no 'update' or 'notify' method")
                results.append((True, res))
            except Exception as exc:
                results.append((False, exc))
        return results


class FactoryLoader:
    def __init__(self, name):
        self.name = name
        if name not in FACTORIES:
            raise ValueError(f"No factory found for: {name}")
        self.classes = FACTORIES[name]

    def create(self, *args, **kwargs):
        """Create and return the first registered class instance with provided args/kwargs."""
        cls = self.classes[0]
        return cls(*args, **kwargs)


class CommandLoader:
    def __init__(self, name):
        self.name = name
        if name not in COMMANDS:
            raise ValueError(f"No command found for: {name}")
        self.handlers = COMMANDS[name]

    def execute(self, *args, **kwargs):
        """Execute all registered handlers for this command. Return list of (success, result)."""
        results = []
        for handler in self.handlers:
            try:
                if callable(handler):
                    res = handler(*args, **kwargs)
                else:
                    method = getattr(handler, 'execute', None) or getattr(handler, '__call__', None)
                    if callable(method):
                        res = method(*args, **kwargs)
                    else:
                        raise TypeError(f"Command handler '{handler.__class__.__name__}' has no executable method")
                results.append((True, res))
            except Exception as exc:
                results.append((False, exc))
        return results
