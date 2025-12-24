import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

# Panjang body
link_lengths = [2.5, 2, 1.5]

# Rotasi
def rot_z(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([
        [c, -s, 0],
        [s,  c, 0],
        [0,  0, 1]
    ])

def rot_y(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([
        [ c, 0,  s],
        [ 0, 1,  0],
        [-s, 0,  c]
    ])

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d', facecolor='lightgray')
ax.set_xlim(0, 10)
ax.set_ylim(0, 10) 
ax.set_zlim(0, 10) 
ax.set_box_aspect([1, 1, 1])
ax.view_init(elev=30, azim=45)
ax.set_title("3-DOF Manipulator")

line, = ax.plot([], [], [], '-ob', linewidth=3)
quivers = []

def init():
    return line,

def update(frame):
    global quivers
    for q in quivers:
        q.remove()
    quivers = []

    theta1 = np.radians(45 * np.sin(0.02 * frame))      
    theta2 = np.radians(30 * np.abs(np.sin(0.03 * frame)))  
    theta3 = np.radians(20 * np.sin(0.04 * frame))     

    # Posisi awal
    positions = [np.array([4, 4, 0])]
    R = np.eye(3)

    # Joint 1: rotasi Z
    R1 = rot_z(theta1)
    R = R @ R1
    p1 = positions[-1] + R @ np.array([link_lengths[2], 2, 3]) #222 2 x=kedua y ketiga
    positions.append(p1)

    # Joint 2: rotasi Y
    R2 = rot_y(theta2)
    R = R @ R2
    p2 = positions[-1] + R @ np.array([link_lengths[1], 4, 3]) #100
    positions.append(p2)

    # Joint 3: rotasi Z
    R3 = rot_z(theta3)
    R = R @ R3
    p3 = positions[-1] + R @ np.array([link_lengths[2], 0, -2])
    positions.append(p3)

    pos_np = np.array(positions)
    line.set_data(pos_np[:, 0], pos_np[:, 1])
    line.set_3d_properties(pos_np[:, 2])

    R = np.eye(3)
    for i in range(3):
        if i == 0:
            R = rot_z(theta1)
        elif i == 1:
            R = R @ rot_y(theta2)
        elif i == 2:
            R = R @ rot_z(theta3)

        origin = positions[i]
        x_axis = R @ np.array([0.4, 0, 0])
        y_axis = R @ np.array([0, 0.4, 0])
        z_axis = R @ np.array([0, 0, 0.4])
        quivers.append(ax.quiver(*origin, *x_axis, color='r'))
        quivers.append(ax.quiver(*origin, *y_axis, color='g'))
        quivers.append(ax.quiver(*origin, *z_axis, color='b'))

    return line,

ani = FuncAnimation(fig, update, init_func=init, frames=300, interval=50, blit=False)
plt.show()
