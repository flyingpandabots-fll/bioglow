from pybricks.robotics import DriveBase
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Color, Icon, Port, Direction, Stop
from pybricks.tools import wait, StopWatch
from pybricks.hubs import PrimeHub
# The speeds the robot starts with (same numbers as before).
DEFAULT_SETTINGS = (300, 900, 300, 900)
hub = PrimeHub()

left_arm = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_arm = Motor(Port.F, Direction.COUNTERCLOCKWISE)
left_motor = Motor(Port.E, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.B, Direction.CLOCKWISE)
lcolor_sensor = ColorSensor(Port.C)
rcolor_sensor = ColorSensor(Port.D)
drive_base = DriveBase(left_motor, right_motor, 55,115)
drive_base.use_gyro(True)
drive_base.settings(*DEFAULT_SETTINGS)


def breakpoint():
  # Wait for any button to be pressed, and save the result.
  pressed = []
  while not any(pressed):
      pressed = hub.buttons.pressed()
      wait(10)

  # Wait for all buttons to be released.
  while any(hub.buttons.pressed()):
      wait(10)

def start_run():
  # Every run starts from the same state, no matter what ran before.
  wait_for_gyro()
  # Call right before every menu option so every run starts the same way.
  # These are the same reset steps rr_es already uses. use_gyro(False)
  # also stops the drive base, so nothing is left holding from the last run.
  drive_base.use_gyro(False)
  wait(20)
  drive_base.reset()
  wait(20)
  drive_base.use_gyro(True)
  # Same speeds the robot has right after the program starts.
  drive_base.settings(*DEFAULT_SETTINGS)

def wait_for_gyro(max_wait_ms=1000):
  # If the gyro has not calibrated yet, turn the light red and wait
  # (up to 1 second) for it. Keep the robot still while it is red.
  # Most of the time the gyro is ready and this does not wait at all.
  while not hub.imu.ready():
      hub.light.on(Color.RED)
      timer = StopWatch()
      if timer.time() < max_wait_ms:
          wait(10)
  hub.light.on(Color.GREEN)


def check_gyro():
    """
    Run this as a menu option or before a match:
    1. Checks stationary drift for 3 seconds (turns RED if drifting > 0.5 deg).
    2. Lets you turn the robot by hand to verify 90/360 degree accuracy.
    3. Press any button to exit.
    """
    wait_for_gyro()
    hub.imu.reset_heading(0)
    hub.display.icon(Icon.PAUSE)
    
    # Step 1: 3-second stationary drift check
    wait(3000)
    drift = abs(hub.imu.heading())
    
    if drift > 0.5:
        # Gyro is drifting! Reboot hub flat on the table.
        hub.light.on(Color.RED)
        hub.speaker.beep(200, 600)
        hub.display.icon(Icon.SAD)
        print("GYRO DRIFT DETECTED:", drift)
        breakpoint()
        return

    # Step 2: Live angle display (turn robot 90 or 360 deg by hand to verify)
    hub.light.on(Color.GREEN)
    hub.speaker.beep(600, 150)
    
    while not any(hub.buttons.pressed()):
        angle = round(hub.imu.heading())
        # Scroll or print live angle to Pybricks terminal
        print("Heading:", angle)
        if abs(angle) < 100:
            hub.display.number(angle)
        else:
            hub.display.char("3" if abs(angle) >= 355 else "+")
        wait(100)
        
    # Wait for button release before returning to menu
    while any(hub.buttons.pressed()):
        wait(10)


