from base_robot import *

# left side magenta
# Add good comments, such as what the mission is supposed to do,
# how to align the robot in home, any initial starting instructions,
# such as how it should be loaded with anything, arm positions, etc.


# When we run this program from the master program, we will call this
# "Run(br)" method.
def Run(br: BaseRobot):
    # Your mission code goes here, step-by-step
    # It MUST be indented just like the lines below

    # dad
    br.driveForDistance(
        distance=100,
        speedPct=90,
        then=Stop.NONE,
        waiting=True,
        accelerationPct=75,
    )

    br.driveArcDist(
        radius=1600,
        dist=350,
        speedPct=90,
        then=Stop.NONE,
        waiting=True,
        accelerationPct=75,
    )

    br.driveArcDist(
        radius=-1600,
        dist=320,
        speedPct=85,
        then=Stop.BRAKE,
        waiting=True,
        accelerationPct=70,
    )

    br.moveRightAttachmentMotorForMillis(millis=500, speedPct=-100)

    br.driveArcDist(
        radius=-700,
        dist=-800,
        speedPct=100,
        then=Stop.NONE,
        waiting=True,
        accelerationPct=100,
    )


# Leave everything below here and don't type anything below this line
# If running this program directly (not from the master program), this is
# how we know it is running directly. In which case, this method will
# create a BaseRobot and run the Run(br) method above.
# In other words, keep these three lines at the bottom of your code and
# everything will be fine.
# if you don't understand this, ask your mentor or instructor for help.
if __name__ == "__main__":
    br = BaseRobot()
    Run(br)
