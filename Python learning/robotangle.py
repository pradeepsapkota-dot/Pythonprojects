import numpy as np

def create_transform(angle, trans):
    theta = np.radians(angle)
    c = np.cos(theta)
    s = np.sin(theta)
    tx = trans * c
    ty = trans * s
    return np.array([
        [c, -s, tx],
        [s,  c, ty],
        [0,  0,  1]
    ])

def inverse_kinematics(x, y, link1, link2):
    r = np.sqrt(x**2 + y**2)
    max_reach = link1 + link2
    min_reach = abs(link1 - link2)

    if r > max_reach:
        print(f"⚠️  Target ({x}, {y}) is out of reach (distance={r:.2f}mm, max={max_reach}mm)")
        print(f"    Snapping to nearest reachable point...")
        x = x * max_reach / r
        y = y * max_reach / r
        r = max_reach

    if r < min_reach:
        print(f"⚠️  Target too close (distance={r:.2f}mm, min={min_reach}mm)")
        print(f"    Snapping to nearest reachable point...")
        x = x * min_reach / r
        y = y * min_reach / r
        r = min_reach

    # Law of cosines → θ2
    cos_theta2 = (r**2 - link1**2 - link2**2) / (2 * link1 * link2)
    cos_theta2 = np.clip(cos_theta2, -1, 1)

    theta2_up   =  np.arccos(cos_theta2)
    theta2_down = -np.arccos(cos_theta2)

    # θ1 from atan2
    alpha      = np.arctan2(y, x)
    beta_up    = np.arctan2(link2 * np.sin(theta2_up),   link1 + link2 * np.cos(theta2_up))
    beta_down  = np.arctan2(link2 * np.sin(theta2_down), link1 + link2 * np.cos(theta2_down))

    theta1_up   = alpha - beta_up
    theta1_down = alpha - beta_down

    return (np.degrees(theta1_up),   np.degrees(theta2_up),   "elbow-up"), \
           (np.degrees(theta1_down), np.degrees(theta2_down), "elbow-down")

# ─── Your inputs ────────────────────────────────────────────
link1 = 70   # mm
link2 = 46   # mm

x = float(input("Enter target X (mm): "))
y = float(input("Enter target Y (mm): "))

# ─── Inverse kinematics ─────────────────────────────────────
sol_up, sol_down = inverse_kinematics(x, y, link1, link2)
a1_up,  a2_up,  _ = sol_up
a1_dn,  a2_dn,  _ = sol_down

print(f"\n{'='*40}")
print(f"  Target point : ({x:.1f}, {y:.1f}) mm")
print(f"  Arm reach    : {link1 + link2} mm")
print(f"{'='*40}")
print(f"\n  [Elbow-UP]")
print(f"    angle1 = {a1_up:.2f}°")
print(f"    angle2 = {a2_up:.2f}°")
print(f"\n  [Elbow-DOWN]")
print(f"    angle1 = {a1_dn:.2f}°")
print(f"    angle2 = {a2_dn:.2f}°")
print(f"{'='*40}")

# ─── Forward kinematics verification ────────────────────────
print(f"\n  Verification (forward kinematics):")
for a1, a2, name in (sol_up, sol_down):
    H01 = create_transform(a1, link1)
    H12 = create_transform(a2, link2)
    H02 = H01 @ H12
    p   = H02 @ np.array([[0], [0], [1]])
    print(f"    [{name}] → x={p[0,0]:.2f}mm, y={p[1,0]:.2f}mm")