import numpy as np  # type: ignore
angle1 = float(input("Enter the angle 1 = "))
angle2 = float(input("Enter the angle 2= "))
angle3 = float(input("Enter the angle 3= "))
link1 = float(input("Enter the link length 1= "))
link2 = float(input("Enter the link length 2= "))
link3 = float(input("Enter the link length 3= "))
link4 = float(input("Enter the link length 4= "))

def rotation_z(angle, trans):
    theta = np.radians(angle)
    c = np.cos(theta)
    s = np.sin(theta)
    tz = trans
    return np.array([
        [c,-s, 0, 0],
        [s, c, 0, 0],
        [0, 0, 1, tz],
        [0, 0, 0, 1]
    ])
def rotation_x_transl_z(angle, trans):
    theta = np.radians(angle)
    c = np.cos(theta)
    s = np.sin(theta)
    tz = trans
    return np.array([
        [1,0, 0, 0],
        [0, c, -s, 0],
        [0, s, c, tz],
        [0, 0, 0, 1]
    ])
def rotation_x_transl_y(angle, trans):
    theta = np.radians(angle)
    c = np.cos(theta)
    s = np.sin(theta)
    ty = trans
    return np.array([
        [1,0, 0, 0],
        [0, c, -s, ty],
        [0, s, c, 0],
        [0, 0, 0, 1]
    ])
def transl_y(angle, trans):
    theta = np.radians(angle)
    c = np.cos(theta)
    s = np.sin(theta)
    ty = trans
    return np.array([
        [1,0, 0, 0],
        [0, 1, 0, ty],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])
origin = np.array([[0],[0],[0],[1]])
T0  = rotation_z(angle1, link1)
T1  = rotation_x_transl_z(angle2, link2)
T2  = rotation_x_transl_y(angle3, link3)
T3  = transl_y(0,link4)
result = T0@T1@T2@T3@origin
print(result)