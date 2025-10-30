# PLACE will put the toy robot on the table in position X,Y and facing NORTH, SOUTH, EAST or WEST
# The origin (0,0) can be considered to be the SOUTH WEST most corner
# The application should discard all commands in the sequence until a valid PLACE command has been executed.
# Input can be from a file, or from standard input, as the developer chooses.
# Provide test data to exercise the application.
# The application should handle error states appropriately and be robust to user input

import re
import sys

from constants import Orientation, Turn
from custom_exceptions import RobotFellException
from entities import ToyRobot, TableTop
from logger import logger


def main():
    table = TableTop(5, 5)
    ctr = 97
    while True:
        print(f'{chr(ctr)})----------------')
        is_placed = False
        while True:
            try:
                cmd = input()
                logger.debug(cmd)
                rm = _place_command(cmd)
                if rm:
                    toy_robot = ToyRobot(int(rm[0]), int(rm[1]), rm[2], table)
                    is_placed = True
                if is_placed:
                    output = _sequence_command(cmd, toy_robot)
                    if cmd == 'REPORT':
                        print(output)
                        break
            except RobotFellException as e:
                logger.debug(str(e))
            except EOFError as e:
                logger.debug(str(e))
                sys.exit(0)
        ctr += 1


def _place_command(command:str) -> tuple:
    regex_match = re.match(r'^PLACE\s(\d*),(\d*),(NORTH|SOUTH|EAST|WEST)$', command)
    if regex_match:
        return int(regex_match[1]), int(regex_match[2]), Orientation[regex_match[3]],


def _sequence_command(command:str, toy_robot: ToyRobot) -> None | str:
    if command == 'MOVE':
        toy_robot.move()
    elif command == 'LEFT':
        toy_robot.turn(Turn['LEFT'])
    elif command == 'RIGHT':
        toy_robot.turn(Turn['RIGHT'])
    elif command == 'REPORT':
        return f"Output: {toy_robot.coordinates[0]},{toy_robot.coordinates[1]},{toy_robot.orientation.name}\n"


if __name__=='__main__':
    main()