# Type help("robodk.robolink") or help("robodk.robomath") for more information
# Press F5 to run the script
# Documentation: https://robodk.com/doc/en/RoboDK-API.html
# Reference:     https://robodk.com/doc/en/PythonAPI/robodk.html
# Note: It is not required to keep a copy of this file, your Python script is saved with your RDK project

# You can also use the new version of the API:
from robodk import robolink    # RoboDK API
from robodk import robomath    # Robot toolbox
import time
def main():
    RDK = robolink.Robolink()
    print('To edit this program:\nright click on the Python program, then, select "Edit Python script"')
    robot=RDK.Item("Dobot MG400", robolink.ITEM_TYPE_ROBOT)
    frame= RDK.Item('RefSuctionCup',robolink.ITEM_TYPE_FRAME)
    pick=RDK.Item('Pick 1',robolink.ITEM_TYPE_TARGET)
    pick.Copy()
    apporach_pick=frame.Paste()
    apporach_pick.setName('AppPick')
    apporach_pick.setPose(apporach_pick.Pose()*robomath.transl(0,0,50))
    
    pick2=RDK.Item('Pick3',robolink.ITEM_TYPE_TARGET)
    pick2.Copy()
    apporach_pick2=frame.Paste()
    apporach_pick2.setName('AppPick2')
    apporach_pick2.setPose(apporach_pick2.Pose()*robomath.transl(0,0,50))

    pick3=RDK.Item('Pick4',robolink.ITEM_TYPE_TARGET)
    pick3.Copy()
    apporach_pick3=frame.Paste()
    apporach_pick3.setName('AppPick3')
    apporach_pick3.setPose(apporach_pick3.Pose()*robomath.transl(0,0,50))
    place=RDK.Item('Box',robolink.ITEM_TYPE_TARGET)
    place.Copy()
    apporach_place=frame.Paste()
    apporach_place.setName('AppBox')
    apporach_place.setPose(apporach_place.Pose()*robomath.transl(0,0,50))

    robot.MoveJ(apporach_pick)
    robot.MoveL(pick)
    robot.MoveJ(apporach_pick)
    robot.setDO('1',1)
    robot.Pause(200)
    robot.MoveJ(apporach_place)
    robot.MoveL(place)
    robot.setDO('1',0)
    robot.Pause(200)
    robot.MoveL(apporach_place)
    robot.MoveJ(apporach_pick2)
    robot.MoveL(pick2)
    robot.MoveJ(apporach_pick2)
    robot.setDO('1',1)
    robot.Pause(200)
    robot.MoveJ(apporach_place)
    robot.MoveL(place)
    robot.setDO('1',0)
    robot.Pause(200)
    robot.MoveL(apporach_place)
    robot.MoveJ(apporach_pick3)
    robot.MoveL(pick3)
    robot.MoveJ(apporach_pick3)
    robot.setDO('1',1)
    robot.Pause(200)
    robot.MoveJ(apporach_place)
    robot.MoveL(place)
    robot.setDO('1',0)
    robot.Pause(200)
    robot.MoveL(apporach_place)

if __name__=="__main__":
    main()