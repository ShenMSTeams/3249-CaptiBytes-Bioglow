from pybricks.tools import wait
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from distance_sensor import AndySensor

#window to the past/no attachment
def MissionFour(robot:DriveBase, left_attachment_motor, right_attachment_motor, eyes: AndySensor):
   print("Mission Four")
  #window to the past mission launch number two
   robot.straight(100)
   robot.turn(45)
   robot.straight(500)
   robot.straight(-500)		#-The code for this is good