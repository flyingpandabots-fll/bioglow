from pybricks.robotics import DriveBase
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Icon, Port, Direction, Stop
from pybricks.tools import wait
from pybricks.hubs import PrimeHub
from robot import drive_base, breakpoint
def vine_mission():
    # Go to vine mission
    drive_base.turn(48)
    #breakpoint()
    drive_base.straight(-490)
    #breakpoint()
    drive_base.settings(100, 100, 100, 100)
    drive_base.turn(-38)
    #breakpoint()
    #Go slow and push vine down
   
    drive_base.straight(-120)
    drive_base.turn(2)
    drive_base.straight(130)
    drive_base.settings(300, 900, 300, 900)
    
    # Go back home
   
    drive_base.turn(45)
    drive_base.straight(700)
    drive_base.stop()