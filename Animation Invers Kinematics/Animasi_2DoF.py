import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Panjang segmen
L1 = 30
L2 = 20

# Origin kaki robot
origin = (0, 0)

# Target tetap (di luar jangkauan)
target_world = (25,20)

# Fungsi inverse kinematics dengan fallback
def inverse_kinematics(x, y):
    D = np.hypot(x, y)
    max_reach = L1 + L2

    # Arah ke target (unit vector)
    angle_to_target = np.arctan2(y, x)

    if D > max_reach:
        theta1 = angle_to_target
        theta2 = 0
        return theta1, theta2, True

    cos_theta2 = (x**2 + y**2 - L1**2 - L2**2) / (2 * L1 * L2)
    theta2 = np.arccos(np.clip(cos_theta2, -1.0, 1.0))

    k1 = L1 + L2 * np.cos(theta2)
    k2 = L2 * np.sin(theta2)
    theta1 = np.arctan2(y, x) - np.arctan2(k2, k1)

    return theta1, theta2, False

# Setup plot
fig, ax = plt.subplots()
ax.set_xlim(-50, 50)
ax.set_ylim(-50, 50)
ax.set_aspect('equal')
ax.grid(True)
plt.title("Animasi Gerakan Kaki Robot")

# Inisialisasi garis kaki
line_kaki, = ax.plot([], [], 'bo-', label='Kaki Robot')
target_dot, = ax.plot([target_world[0]], [target_world[1]], 'rx', markersize=10, label='Target')

# Interpolasi animasi dari posisi awal ke posisi target
num_frames = 100
x_interp = np.linspace(0, target_world[0], num_frames)
y_interp = np.linspace(-50, target_world[1], num_frames)

def update(frame):
    x_target = x_interp[frame]
    y_target = y_interp[frame]

    theta1, theta2, unreachable = inverse_kinematics(x_target, y_target)

    # Hitung titik sendi
    x0, y0 = origin
    x1 = x0 + L1 * np.cos(theta1)
    y1 = y0 + L1 * np.sin(theta1)
    x2 = x1 + L2 * np.cos(theta1 + theta2)
    y2 = y1 + L2 * np.sin(theta1 + theta2)

    # Update garis kaki
    line_kaki.set_data([x0, x1, x2], [y0, y1, y2])

    if unreachable:
        print(f"Frame {frame}: Target di luar jangkauan. Kaki diarahkan ke arah target.")
    else:
        print(f"Frame {frame}: theta1 = {np.degrees(theta1):.2f}°, theta2 = {np.degrees(theta2):.2f}°")

    return line_kaki, target_dot

# Buat animasi
ani = FuncAnimation(fig, update, frames=num_frames, interval=50, blit=True)
plt.legend()
plt.show()
