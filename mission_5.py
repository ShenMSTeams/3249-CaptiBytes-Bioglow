from pybricks.tools import wait
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from distance_sensor import AndySensor


def MissionFive(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor, color_sensor:ColorSensor):
    print("Mission Five")
    #reaching roots
    robot.reset()
    robot.drive(200,0)
    eyes.wait_for_wall(180)
    robot.stop()
    #robot.straight(850)
    left_attachment_motor.run_time(1000,1500)
    robot.straight(80)
    left_attachment_motor.run_time(-1000,1000)
    robot.straight(-130)
    robot.turn(-45)
    robot.turn(45)
    robot.stop()
    robot.turn(5)
    robot.turn(-5)
    robot.straight(15)
    robot.straight(-100)
    robot.turn(90)
    robot.straight(265)
    robot.turn(-95)
    robot.straight(155)
    robot.turn(4)
    left_attachment_motor.run_time(1500,1900)
    robot.straight(-220)