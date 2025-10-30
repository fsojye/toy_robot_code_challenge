import pytest
from entities import TableTop, ToyRobot
from constants import Orientation
from custom_exceptions import RobotFellException


@pytest.mark.parametrize('orientation, expected', [
    ('WEST', (0,1)),
    ('EAST', (2,1)),
    ('SOUTH', (1,0)),
    ('NORTH', (1,2))
])
def test_move_object_given_not_out_of_bounds_must_return_expected_value(orientation, expected):
    table = TableTop(5, 5)
    object = ToyRobot(1,1,Orientation[orientation], table)
    object.move()

    assert object.coordinates == expected


@pytest.mark.parametrize('orientation, coordinates', [
    ('WEST', (0, 9)),
    ('EAST', (4, 9)),
    ('SOUTH', (0, 0)),
    ('NORTH', (4, 9))
])
def test_move_object_given_out_of_bounds_must_raise_robot_fell_exception(orientation, coordinates):
    table = TableTop(5, 10)
    object = ToyRobot(*coordinates, Orientation[orientation], table)
    with pytest.raises(RobotFellException):
        object.move()