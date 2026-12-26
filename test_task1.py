import pytest
from task1 import find_winners


params = (([123, 145, 346, 246, 235, 166, 112, 351, 436], ([346, 166, 436], 3)),
          ([123, 145], ([], 0)), ([123], ([], 0)), (["one", "two"], ([], 0)),
          (["one"], ([], 0)), (["one", "two", "three"], (["three"], 1)), ([], ([], 0)))

@pytest.mark.parametrize('items, winners', params)
def test_find_winners(items, winners):
    assert find_winners(items) == winners