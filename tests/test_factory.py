import pytest
from pytterns import factory, load
from pytterns.core.decorators import FACTORIES


@pytest.fixture(autouse=True)
def reset_factories():
    orig = FACTORIES.copy()
    FACTORIES.clear()
    try:
        yield
    finally:
        FACTORIES.clear()
        FACTORIES.update(orig)


def test_factory_creates_instance():
    @factory('svc')
    class Service:
        def __init__(self, name):
            self.name = name

    inst = load.factory('svc').create('x')
    assert inst.__class__.__name__ == 'Service'
    assert inst.name == 'x'


def test_factory_missing_raises():
    with pytest.raises(ValueError):
        load.factory('nope')
