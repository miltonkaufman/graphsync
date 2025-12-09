import pytest


def test_namespace_alias():
    with pytest.raises(ImportError):
        from graphsync import nx


def test_namespace_nesting():
    with pytest.raises(ImportError):
        from graphsync.exception import NetworkX
