from enum import Enum


class Orientation(Enum):
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3


class Turn(Enum):
    LEFT = -1
    RIGHT = 1