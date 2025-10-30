
from __future__ import annotations

from constants import Orientation, Turn
from custom_exceptions import RobotFellException


class TableTop:
    def __init__(self, width: int, height: int):
        self._height = height
        self._width = width
        self._objects = []

    def place(self, object: ToyRobot):
        self._check_rules(object.coordinates[0], object.coordinates[1])
        self._objects.append(object)

    def move(self, object: ToyRobot, new_x: int, new_y: int):
        self._check_rules(new_x, new_y)
        object.coordinates = (new_x, new_y)

    def turn(self, object: ToyRobot, new_orientation: Orientation):
        object.orientation = new_orientation

    def _check_rules(self, x:int, y:int):
        rules = [
            x < self.width,
            x >= 0,
            y < self.height,
            y >= 0
        ]
        if False in rules:
            raise RobotFellException('Out of bounds')

    @property
    def height(self):
        return self._height

    @property
    def width(self):
        return self._width


class ToyRobot:
    def __init__(self, x:int, y:int, orientation:Orientation, table: TableTop):
        self._coordinates = (x, y)
        self._orientation = orientation
        self._table = table
        self.place()

    def place(self):
        self.table.place(self)

    def move(self):
        change_map = { 'EAST': (1,0), 'WEST': (-1,0), 'NORTH': (0,1), 'SOUTH': (0,-1) }
        change = change_map[self.orientation.name]

        new_coordinates = tuple(sum(item) for item in zip(self._coordinates, change))
        self.table.move(self, new_coordinates[0], new_coordinates[1])

    def turn(self, turn: Turn):
        new_orientation_value = (self.orientation.value + turn.value) % 4
        new_orientation = Orientation(new_orientation_value)
        self.table.turn(self, new_orientation)

    @property
    def orientation(self) -> Orientation:
        return self._orientation

    @orientation.setter
    def orientation(self, value: Orientation):
        self._orientation = value

    @property
    def coordinates(self) -> tuple:
        return self._coordinates

    @coordinates.setter
    def coordinates(self, value: tuple):
        self._coordinates = value

    @property
    def table(self):
        return self._table