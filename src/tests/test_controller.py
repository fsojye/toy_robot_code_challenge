import pytest
from controller import _place_command
from constants import Orientation

@pytest.mark.parametrize('command, expected', [
    ('PLACE 0,0,NORTH', (0,0,Orientation.NORTH)),
    ('PLACE 1,2,NORTH', (1,2,Orientation.NORTH)),
    ('PLACE 321,213,WEST', (321,213,Orientation.WEST)),
    ('PLACE 321,213,WEEEEEEST', None),
    ('SPLACE 321,213,NORTH', None),
    ('MOVE', None)
])
def test_place_command_given_command_must_return_expected_value(command, expected):
    actual = _place_command(command)
    assert actual == expected