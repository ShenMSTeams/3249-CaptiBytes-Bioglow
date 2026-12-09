from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from distance_sensor import AndySensor

#blue base/the jig is up
#forest elder/the uprooter(blue)
#humongous fungus/the uprooter(blue)
#leaf-cutter frenzy/no attachment
#keystone species/fiona flinger(blue)
def MissionOne(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor):
   print("Mission one")
#blue base
   robot.straight(655)		
   robot.turn(60)
   robot.straight(50)
   left_attachment_motor.run_time(1000,700)
   robot.turn(-23)
   robot.straight(50)
   left_attachment_motor.run_time(-1000,500)
   robot.straight(-91)
   robot.turn(-12)
   #make slowerrrrrrrrr!!!!!!!!!!!!!!
   #left_attachment_motor.control.limits(speed=100)
   left_attachment_motor.run_time(125,500)
   robot.turn(10)
   left_attachment_motor.run_time(-700,1000)
   robot.turn(-60)
   robot.straight(50)
   left_attachment_motor.run_time(500,500)
   robot.straight(-150)
   robot.straight(100)
   robot.turn(-45)
   robot.straight(400)
   left_attachment_motor.run_time(500,500)
   robot.turn(110)
   robot.settings(straight_speed=25)
   robot.straight(170)
   robot.settings(straight_speed=200)
   robot.straight(-50)
   robot.turn(-50)
   robot.straight(-350)