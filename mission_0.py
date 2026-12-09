from pybricks.tools import wait
from distance_sensor import AndySensor

#The red base launcher is called sir launch a lot 
#flip the rock/the rock n roller(red)
def MissionZero(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor):
   print("Mission Zero")
   #flip the rock
   robot.straight(430)	
   robot.straight(-430)	#-Make sure robot doesn’t go to far and doesn’t breaks the mission
