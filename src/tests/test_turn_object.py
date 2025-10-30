import pytest
from entities import TableTop, ToyRobot
from constants import Orientation, Turn


@pytest.mark.parametrize('orientation, turn, expected', [
    ('NORTH', 'RIGHT', 'EAST'),
    ('EAST', 'RIGHT', 'SOUTH'),
    ('SOUTH', 'RIGHT', 'WEST'),
    ('WEST', 'RIGHT', 'NORTH'),
    ('NORTH', 'LEFT', 'WEST'),
    ('WEST', 'LEFT', 'SOUTH'),
    ('SOUTH', 'LEFT', 'EAST'),
    ('EAST', 'LEFT', 'NORTH'),
])
def test_turn_object_must_return_expected_value(orientation, turn, expected):
    table = TableTop(5, 5)
    object = ToyRobot(1,1,Orientation[orientation], table)
    object.turn(Turn[turn])
    assert object.orientation.name == expected