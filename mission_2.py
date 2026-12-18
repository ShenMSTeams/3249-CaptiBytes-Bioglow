from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from distance_sensor import AndySensor
def MissionTwo(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor, color_sensor: ColorSensor):
    print("Mission Two")
   
  
    #drone survey and Biochentric architecture.
    #make sure to hit tab
    #download mission main.
    #Straight to  push up LIDAR
    robot.reset
    left_attachment_motor.run_time(100,1000)
    robot.straight(750)
    # Turn and Push 
    robot.turn(-70)
    # Turn Back
    robot.turn(70)
    #go Backwards
    robot.straight(-160)
    robot.turn(-90)
    #push in skylight
    robot.straight(480)
    robot.turn(90)
    robot.straight(80)
    left_attachment_motor.run_time(-700,500)
    robot.straight(-40)
    robot.turn(-8)
    left_attachment_motor.run_time(1000,1000)
    
    #to blue base
    robot.turn(90)
    robot.straight(200)
    robot.turn(-90)
    robot.straight(664)
    robot.turn(50)
    robot.straight(400)