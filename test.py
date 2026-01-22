import pytest
from main import check_even

@pytest.mark.parametrize(
    "number, expected",
    [
        (2, True),
        (4, True),
        (0, True),
        (1, False),
        (3, False),
        (-1, False),
    ]
)
def test_check_even(number, expected):
    assert check_even(number) == expected
