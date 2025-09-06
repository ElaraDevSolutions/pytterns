import pytest
from pytterns.core.decorators import strategy, STRATEGIES, chain, CHAINS
from pytterns.core.loaders import StrategyLoader, ChainLoader


@pytest.fixture(autouse=True)
def reset_registries():
    # Save current registries, provide a clean registry for tests in this module,
    # then restore the originals to avoid interfering with other test modules.
    orig_strategies = STRATEGIES.copy()
    orig_chains = CHAINS.copy()
    STRATEGIES.clear()
    CHAINS.clear()
    try:
        yield
    finally:
        STRATEGIES.clear()
        STRATEGIES.update(orig_strategies)
        CHAINS.clear()
        CHAINS.update(orig_chains)


def test_empty_strategy_group_raises():
    with pytest.raises(ValueError, match="No strategy found for strategy: nonexistent"):
        StrategyLoader("nonexistent")


def test_strategy_single_method_called_via_loader():
    @strategy("solo_group")
    class Solo:
        def execute(self):
            return "solo_result"

    loader = StrategyLoader("solo_group")
    # When a strategy instance exposes only one public method, loader should call it and
    # return its result directly (implementation detail of StrategyLoader).
    assert loader.execute() == "solo_result"


def test_strategy_single_method_return_none():
    @strategy("solo_none")
    class SoloNone:
        def execute(self):
            return None

    loader = StrategyLoader("solo_none")
    assert loader.execute() is None


def test_decorator_registers_instance_not_class():
    @strategy("reg_group")
    class Reg:
        def check(self, value):
            return True

    # The decorator should register an instance of the class
    assert "reg_group" in STRATEGIES
    assert len(STRATEGIES["reg_group"]) == 1
    assert isinstance(STRATEGIES["reg_group"][0], Reg)


def test_chain_handle_with_args_and_kwargs(capsys):
    results = []

    @chain("args_chain", order=1)
    class HandlerArgs:
        def handle(self, a, b=0):
            print(f"handled {a} {b}")
            results.append((a, b))

    loader = ChainLoader("args_chain")
    loader.handle(7, b=9)

    captured = capsys.readouterr()
    assert "handled 7 9" in captured.out
    assert results == [(7, 9)]


def test_chain_same_order_preserves_registration_order(capsys):
    @chain("same_order", order=1)
    class First:
        def handle(self, value):
            print("First")

    @chain("same_order", order=1)
    class Second:
        def handle(self, value):
            print("Second")

    loader = ChainLoader("same_order")
    loader.handle(None)

    captured = capsys.readouterr()
    # sort is stable, so First should appear before Second even when order is equal
    assert captured.out.strip().splitlines() == ["First", "Second"]
