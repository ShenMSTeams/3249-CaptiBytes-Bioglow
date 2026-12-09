from pybricks.tools import wait
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from distance_sensor import AndySensor

#exploding seeds/boom bloom(red)  
def MissionThree(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor):
   print("Mission Three")
   #exploding seeds/


   robot.straight(415)
   left_attachment_motor.run_time(850,1500) 
   robot.straight(-422)		
  			#-The code for exploding seeds is perfect


#drone survey
def MissionTwo(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor):
   print("Mission Two")
#drone survey
  #make sure to hit tab
  #download mission main.
  #Straight to  push up LIDAR
   robot.straight(740)
   # Turn and Push
   robot.turn(-57)
   # Turn Back
   robot.turn(57)
   #go Backwards
   robot.straight(-150)
   robot.turn(-90)
   robot.straight(315)
   robot.turn(90)
   robot.straight(664)
   robot.turn(35)
   robot.straight(400)		#-Make sure the robot goes slower when pushing the lidar
   #robot.turn(45)
   #robot.straight(200)