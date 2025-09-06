from pytterns.core.loaders import StrategyLoader, ChainLoader
from pytterns.core.loaders import ObserverLoader

class load:
    @staticmethod
    def strategy(grouper):
        return StrategyLoader(grouper)
    
    @staticmethod
    def chain(grouper):
        return ChainLoader(grouper)

    @staticmethod
    def observer(event):
        return ObserverLoader(event)
