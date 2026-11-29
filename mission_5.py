from pybricks.tools import wait
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from distance_sensor import AndySensor


def MissionFive(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor):
    print("Mission Five")
   
     #reaching roots
    robot.turn(10)
    robot.straight(600)
    robot.turn(-15)
    robot.straight(220)
    robot.turn(15)
   
    left_attachment_motor.run_time(200, 400,wait=False)
    right_attachment_motor.run_time(200, 400)
    #robot.straight(40)
    #left_attachment_motor.run_time(-200, 1500,wait=False)
    #right_attachment_motor.run_time(-200, 1500)
    #robot.turn(5)
    #robot.straight(50)
    left_attachment_motor.run_time(200, 900,wait=False)
    right_attachment_motor.run_time(200, 900)
    #robot.straight(30)
    robot.straight(-20)
    left_attachment_motor.run_time(200, 250,wait=False)
    right_attachment_motor.run_time(200, 250)
   
    #motor_acceleration=(100000000)
    #left_attachment_motor.run_time(-500, 1000)
    #left_attachment_motor.run_time(500, 1000)
    #robot.turn(9)
    #robot.straight(-700)
    #robot.turn(50)

