import numpy as np  # type: ignore
angle1 = float(input("Enter the angle 1 = "))
angle2 = float(input("Enter the angle 2= "))
link1 = float(input("Enter the link length 1= "))
link2 = float(input("Enter the link length 2= "))

def create_transform(angle, trans):
    theta = np.radians(angle)
    c = np.cos(theta)
    s = np.sin(theta)
    tx = trans*c
    ty = trans*s
    return np.array([
        [c, -s, tx],
        [s,  c, ty],
        [0,  0,  1]
    ])

H_01= create_transform(angle1, link1)
H_12 = create_transform(angle2, link2)

H_02 = H_01 @ H_12
p = np.array([[0], [0], [1]])
result = H_02 @ p

print("a =\n", H_01)
print("\n-----------------\n")
print("b =\n", H_12)
print("\n-----------------\n")
print("c =\n", H_02)
print("\n-----------------\n")
np.set_printoptions(precision=2, suppress=True)
print(f"Final result =\n {result}")

#link1 = 70
#link2 = 46
