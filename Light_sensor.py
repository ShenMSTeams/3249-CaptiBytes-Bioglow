from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

#hub = PrimeHub()
#hub.display.orientation(Side.TOP)
#left_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
#right_motor = Motor(Port.E, Direction.CLOCKWISE)
#robot = DriveBase(left_motor, right_motor,
   #               wheel_diameter=62.4, axle_track=98)
#robot.use_gyro(True)
#sensor = ColorSensor(Port.F)


Color.GREEN = Color(h=152, s=71, v=56)
Color.MAGENTA = Color(h=348, s=96, v=40)
Color.BROWN = Color(h=17, s=78, v=15)
Color.RED = Color(h=359, s=97, v=39)
Color.BLUE = Color(h=219, s=99, v=62)
Color.LIGHT_BLUE = Color(h=195, s=89, v=64)
Color.YELLOW = Color(h=47, s=61, v=100)
Color.WHITE = Color(h=80, s=1, v=99)
#Color.NONE = Color(h=0, s=0, v=0)

# Put your colors in a list or tuple.
#my_colors = (Color.GREEN, Color.MAGENTA, Color.BROWN, Color.RED, Color.BLUE, Color.LIGHT_BLUE, Color.Yellow, Color.WHITE, Color.NONE)

# Save your colors.
#sensor.detectable_colors(my_colors)

# color() works as usual, but now it returns one of your specified colors.
#while True:
#    color = sensor.color()
#    hsv = sensor.hsv()
    # Print the color.
#    print(color)

    # Check which one it is.
#    if color == Color.GREEN:
#        robot.straight(430)
#        robot.straight(-430)
#        robot.stop


#    if color == Color.NONE:
#        robot.stop
#        print("none")

    # Wait so we can read it.
 #   wait(100)