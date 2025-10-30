import pytest
from entities import TableTop, ToyRobot
from constants import Orientation
from custom_exceptions import RobotFellException


@pytest.mark.parametrize('height,width,object_args', [
    (5, 5, [1,1,Orientation.EAST]),
    (5, 5, [1,2,Orientation.WEST]),
    (5, 5, [1,3,Orientation.SOUTH]),
])
def test_place_object_given_valid_object_coords_must_add_object_to_the_board(height,width,object_args):
    table = TableTop(height, width)
    object = ToyRobot(*object_args, table)
    assert object in table._objects


@pytest.mark.parametrize('height,width,object_args', [
    (5, 10, [0,10]),
    (5, 10, [5,0]),
    (5, 10, [0,100]),
    (5, 10, [50,0]),
    (5, 10, [50,100]),
    (50, 50, [0,50]),
    (50, 50, [50,0]),
])
def test_place_object_given_out_of_bounds_object_coords_must_raise_robot_fell_exception(height,width,object_args):
    table = TableTop(height, width)
    with pytest.raises(RobotFellException):
        ToyRobot(*object_args, Orientation.NORTH, table)