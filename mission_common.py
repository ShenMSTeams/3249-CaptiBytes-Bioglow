from pybricks.tools import hub_menu, wait
from Light_sensor import Color

class Mission:
    __base = 1

    def __init__(self, identifier = None) -> None:
        if identifier is None:
            self.number = Mission.__base
            Mission.__base += 1
        else:
            self.number = identifier

    def __call__(self, method):
        self.__method = method
        return self

    def run(self, robot, left_attachment_motor, right_attachment_motor, eyes, color_sensor) -> None:
        self.__method(robot, left_attachment_motor, right_attachment_motor, eyes, color_sensor)

    def __lt__(self, other: Mission) -> bool:
        return self.number < other.number

    def method(self, robot, left_attachment_motor, right_attachment_motor, eyes, color_sensor):
        return lambda: self.run(robot, left_attachment_motor, right_attachment_motor, eyes, color_sensor)

class MissionControl():
    def __init__(self, missions) -> None:
        self.robot = ()
        self.left_attachment_motor = ()
        self.right_attachment_motor = ()
        self.eyes = ()
        self.color_sensor = ()
        # Get all Mission objects defined in the missions class
        methods = (getattr(missions, method) for method in dir(missions))
        self.missions = [method for method in methods if type(method) is Mission]
        # Sort missions by their assigned number
        self.missions.sort()

    def use_robot(self, robot, left_attachment_motor, right_attachment_motor, eyes, color_sensor):
        self.robot = robot
        self.left_attachment_motor = left_attachment_motor
        self.right_attachment_motor = right_attachment_motor
        self.eyes = eyes
        self.color_sensor = color_sensor
        return self

    def run(self) -> None:
        # Display the current order of missions in the console for debugging
        print([mission.number for mission in self.missions])
        
        # hub_menu shows the first item in the list by default on the Hub screen
        chosen = hub_menu(*(mission.number for mission in self.missions))
        
        # Find the mission object that matches the number chosen on the menu
        mission_to_run = None
        chosen_index = 0
        for i, m in enumerate(self.missions):
            if m.number == chosen:
                mission_to_run = m
                chosen_index = i
                break
        
        # Run the selected mission
        mission_to_run.run(self.robot, self.left_attachment_motor, self.right_attachment_motor, self.eyes, self.color_sensor)
        
        # FIX: Rotate the list based on the CHOSEN mission index.
        # This moves the mission we just finished (and everything before it) 
        # to the end of the list. The NEXT mission in sequence will now be at index 0.
        self.missions = self.missions[chosen_index + 1:] + self.missions[:chosen_index + 1]

    def run_all(self):
        # Loop forever so the menu reappears after every mission
        while True:
            self.run()

    def run_keycard(self):
        while True:
            self.robot.reset()
            color = self.color_sensor.color()
            hsv = self.color_sensor.hsv()
            if hsv.h==0 and hsv.s==0 and hsv.v==0:
                wait(100)
                continue
            print(self.color_sensor.hsv())
            if color == Color.GREEN:
                print("Green key card detected - Mission 0")
                self.missions[0].run(self.robot, self.left_attachment_motor, self.right_attachment_motor, self.eyes, self.color_sensor)
           
            elif color == Color.BLUE:
                print("Blue key card detected - Mission 1")
                self.missions[1].run(self.robot, self.left_attachment_motor, self.right_attachment_motor, self.eyes, self.color_sensor)
           
            elif color == Color.LIGHT_BLUE:
                print("Light Blue key card detected - Mission 2")
                self.missions[2].run(self.robot, self.left_attachment_motor, self.right_attachment_motor, self.eyes, self.color_sensor)
           
            elif color == Color.WHITE:
                print("White key card detected - Mission 3")
                self.missions[3].run(self.robot, self.left_attachment_motor, self.right_attachment_motor, self.eyes, self.color_sensor)
           
            elif color == Color.MAGENTA:
                print("Magenta key card detected - Mission 4")
                self.missions[4].run(self.robot, self.left_attachment_motor, self.right_attachment_motor, self.eyes, self.color_sensor)

            elif color == Color.YELLOW:
                print("Yellow key card detected - Mission 5")
                self.missions[5].run(self.robot, self.left_attachment_motor, self.right_attachment_motor, self.eyes, self.color_sensor)
            self.robot.reset()
            wait(100)