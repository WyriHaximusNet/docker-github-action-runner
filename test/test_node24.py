import pytest

def test_node24(host):
    assert 'v24.' in host.run('node -v').stdout
