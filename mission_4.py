from pybricks.tools import wait
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from distance_sensor import AndySensor
from pybricks.pupdevices import ColorSensor

def MissionFour(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor, color_sensor:ColorSensor):
    print("Mission Four")
    robot.reset()

   #Feona keystone speicie!!!!!!!!!
    # Drive forward
    robot.straight(380)

    # Run both motors simultaneously
    left_attachment_motor.run_time(-100, 1000, wait=False)
    right_attachment_motor.run_time(100, 1000)
    wait(400)


    # Run both motors simultaneously in opposite direction
    left_attachment_motor.run_time(600, 800, wait=False)
    right_attachment_motor.run_time(-600, 800)


    # Drive backward
    robot.straight(-400)
    


    
    
    





  
   


   
