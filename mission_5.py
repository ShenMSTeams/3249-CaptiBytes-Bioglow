from pybricks.tools import wait
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from distance_sensor import AndySensor


def MissionFive(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor):
    print("Mission Five")
    robot.reset()
    #reaching roots
    robot.straight(850)
    robot.turn(12)
    left_attachment_motor.run_time(1000,1500)
    robot.straight(10)
    robot.turn(-12)
    robot.straight(-850)
    



    left_attachment_motor.control.limits(speed=1000, acceleration=1000 )
    left_attachment_motor.run_time(1000,1500)
    #left_attachment_motor.run_target(-7000,0)
    
    
    
    
    
    
    
    
    
    #robot.straight(-50)
    #robot.turn(-66)
    #robot.straight(23)
    #left_attachment_motor.run_time(50,100)
    #left_attachment_motor.run_time(500,500)
    #robot.straight(-155)
    #left_attachment_motor.run_time(-1000,1500)
    #robot.straight(80)
    #robot.turn(-50)
    #robot.straight(-55)
    #left_attachment_motor.run_time(1000,1500)
    #robot.straight(285)
    #robot.turn(85)
    #robot.settings(straight_speed=23)
    #robot.straight(95)
    #left_attachment_motor.run_time(1000,1500)