from pybricks.tools import wait
from distance_sensor import AndySensor
from pybricks.pupdevices import ColorSensor
from Light_sensor import Color

def MissionZero(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor, color_sensor: ColorSensor):
    print("Mission Zero")
    robot.reset()
    #flip the rock
    robot.straight(430)
    robot.straight(-430)