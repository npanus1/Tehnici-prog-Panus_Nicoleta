from collections import Counter

import pytest

from arsenal.aparare.detector import suspecti
from arsenal.aparare.parse_auth import pe_ip


def test_pragul_taie():
    esecuri = [
        {"user": "root", "ip": "a"},
        {"user": "admin", "ip": "b"},
        {"user": "test", "ip": "a"},
    ]

    counts = pe_ip(esecuri)

    assert counts == Counter({"a": 2, "b": 1})
    assert suspecti(counts, 2) == [("a", 2)]


def test_prag_invalid():
    with pytest.raises(ValueError):
        suspecti({}, 0)