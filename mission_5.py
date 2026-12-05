from pybricks.tools import wait
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from distance_sensor import AndySensor


def MissionFive(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor):
    print("Mission Five")
    #reaching roots
    robot.reset()
    robot.drive(200,0)
    eyes.wait_for_wall(200)
    robot.stop()
    #robot.straight(850)
    left_attachment_motor.run_time(1000,1500)
    robot.stop()
    robot.straight(20)
    left_attachment_motor.run_time(-1000,1500)
    robot.turn(5)
    robot.straight(-850)