from base_robot import *

# right side white
# Add good comments, such as what the mission is supposed to do,
# how to align the robot in home, any initial starting instructions,
# such as how it should be loaded with anything, arm positions, etc.


# When we run this program from the master program, we will call this
# "Run(br)" method.
def Run(br: BaseRobot):
    # Your mission code goes here, step-by-step
    # It MUST be indented just like the lines below

    # Reset the tray initially to make sure it is in the right position
    br.driveForMillis(millis=400, speedPct=-80, accelerationPct=50)
    br.moveLeftAttachmentMotorForMillis(millis=85, speedPct=100)
    br.driveArcDist(
        radius=158,
        dist=135,
        speedPct=100,
        then=Stop.NONE,
        waiting=True,
        accelerationPct=35,
    )

    # Appoach the exploding seeds
    br.driveForDistance(
        distance=255,
        speedPct=100,
        then=Stop.BRAKE,
        waiting=True,
        accelerationPct=35,
    )

    # Raise the tray to pick up the exploding seeds
    br.moveLeftAttachmentMotorForMillis(millis=160, speedPct=100)

    br.driveForDistance(
        distance=-50, speedPct=30, then=Stop.NONE, waiting=True
    )

    br.driveArcDist(
        radius=-280,
        dist=-152,
        speedPct=30,
        then=Stop.BRAKE,
        waiting=True,
    )
    br.moveLeftAttachmentMotorForMillis(millis=-130, speedPct=80)
    br.driveForDistance(
        distance=580,
        speedPct=50,
        then=Stop.BRAKE,
        waiting=True,
    )
    br.moveRightAttachmentMotorForMillis(millis=1000, speedPct=120)
    wait(300)
    br.moveLeftAttachmentMotorForMillis(millis=230, speedPct=-30)
    br.moveRightAttachmentMotorForMillis(
        millis=1000, speedPct=-100, waiting=False
    )
    br.driveForDistance(
        distance=240, speedPct=80, then=Stop.BRAKE, waiting=True
    )
    br.moveLeftAttachmentMotorForDegrees(degrees=105, speedPct=7)
    br.driveForDistance(
        distance=-135, speedPct=80, then=Stop.BRAKE, waiting=True
    )

    br.moveLeftAttachmentMotorForDegrees(degrees=-60, speedPct=30)
    br.driveForDistance(distance=30, speedPct=80, then=Stop.NONE, waiting=True)
    br.driveArcDist(
        radius=215, dist=140, speedPct=80, then=Stop.NONE, waiting=True
    )
    br.driveForDistance(
        distance=300,
        speedPct=80,
        then=Stop.NONE,
        waiting=True,
        accelerationPct=80,
    )
    br.driveArcDist(
        radius=-800, dist=400, speedPct=80, then=Stop.BRAKE, waiting=True
    )


# Leave everything below here and don't type anything below this line
# If running this program directly (not from the master program), this is
# how we know it is running directly. In which case, this method will
# create a BaseRobot and run the Run(br) method above.
# In other words, keep these three lines at the bottom of your code and
# everything will be fine.
if __name__ == "__main__":
    br = BaseRobot()
    Run(br)
