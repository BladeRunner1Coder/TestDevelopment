import pytest
from task2 import pairs


params = [
            (['Peter', 'Alex', 'John', 'Arthur', 'Richard'], ['Kate', 'Liza', 'Kira', 'Emma', 'Trisha'],
          'Alex и Emma, Arthur и Kate, John и Kira, Peter и Liza, Richard и Trisha'),
            (['Peter', 'Alex'], ['Kate', 'Liza', 'Kira'], 'Кто-то может остаться без пары!'),
            (['Peter', 'Alex'], ['Kate'], 'Кто-то может остаться без пары!'),
            ([], [], ''),
            (['Peter'], [], 'Кто-то может остаться без пары!'),
            (['Peter'], ['Kate'], 'Peter и Kate')
        ]

@pytest.mark.parametrize('boys, girls, expected', params)
def test_pairs(boys, girls, expected):
    assert pairs(boys, girls) == expected


bad_params = [
            (None, ['Kate']),
            (None, ['Kate']),
            (['Peter'], None),
            (['Peter'], None),
            ([1, 2], [3, 4]),
            ([1, 2], [3, 4]),
            ([1, 2], [3, 4]),
            (['Alex', 10], ['Kate', 'Emma']),
            (['Alex', 10], ['Kate', 'Emma']),
            (['Alex', 10], ['Kate', 'Emma'])
            ]

@pytest.mark.parametrize('boys, girls', bad_params)
def test_bad_pairs(boys, girls):
    with pytest.raises(TypeError):
        assert pairs(boys, girls)