import pytest
from pytterns import command, load
from pytterns.core.decorators import COMMANDS


@pytest.fixture(autouse=True)
def reset_commands():
    orig = COMMANDS.copy()
    COMMANDS.clear()
    try:
        yield
    finally:
        COMMANDS.clear()
        COMMANDS.update(orig)


def test_command_function_and_class_handlers():
    called = []

    @command('run')
    def fn(x):
        called.append(('fn', x))
        return 'f'

    @command('run')
    class C:
        def execute(self, x):
            called.append(('C', x))
            return 'c'

    results = load.command('run').execute(5)
    assert any(s and r == 'f' for s, r in results)
    assert any(s and r == 'c' for s, r in results)
    assert ('fn', 5) in called and ('C', 5) in called


def test_command_missing_raises():
    with pytest.raises(ValueError):
        load.command('nope').execute()
