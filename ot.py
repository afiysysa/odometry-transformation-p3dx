import numpy as np
import matplotlib.pyplot as plt
import time
import math
from datetime import datetime
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

print("Program Started")
client = RemoteAPIClient()
sim = client.require('sim')
sim.setStepping(False)
sim.startSimulation()

try:
    w1_Handle = sim.getObject("/rightMotor")
    w2_Handle = sim.getObject("/leftMotor")
except Exception as e:
    print(f"Error: Tidak bisa menemukan motor. {e}")
    sim.stopSimulation()
    quit()

d_xyyaw, d_t = [], []
bod_ang_pos, bod_pos_x, bod_pos_y, t_prv = 0.0, 0.0, 0.0, 0.0

sim.addLog(sim.verbosity_infos, "Mulai merekam data odometry...")
time.sleep(1)
start_time = time.time()
while time.time() - start_time < 30:
    t_now = time.time() - start_time
    w1_ang_vel = sim.getJointVelocity(w1_Handle)
    w2_ang_vel = sim.getJointVelocity(w2_Handle)
    w1_lin_vel, w2_lin_vel = w1_ang_vel * 0.0975, w2_ang_vel * 0.0975
    bod_lin_vel = (w1_lin_vel + w2_lin_vel) / 2
    bod_ang_vel = (w1_lin_vel - w2_lin_vel) / 0.381
    t_diff = t_now - t_prv
    bod_ang_pos += bod_ang_vel * t_diff
    plan_vel_x = bod_lin_vel * math.cos(bod_ang_pos)
    plan_vel_y = bod_lin_vel * math.sin(bod_ang_pos)
    bod_pos_x += plan_vel_x * t_diff
    bod_pos_y += plan_vel_y * t_diff
    d_xyyaw.append([bod_pos_x, bod_pos_y, bod_ang_pos])
    d_t.append(t_now)
    t_prv = t_now

sim.stopSimulation()
print("Perekaman data odometry selesai.")

dat_xyyaw = np.array(d_xyyaw)
dat_t = np.array(d_t)
dat_xyyaw[:, 2] = np.arctan2(np.sin(dat_xyyaw[:, 2]), np.cos(dat_xyyaw[:, 2]))

original_path_xy = dat_xyyaw[:, 0:2]

# matriks rotasi 90 derajat
angle_deg = 90
angle_rad = np.radians(angle_deg)
c, s = np.cos(angle_rad), np.sin(angle_rad)
rotation_matrix = np.array([[c, -s], [s, c]])

# vektor translasi
translation_vector = np.array([2, 3])

# Eksperimen 1
path_rotated_only = (rotation_matrix @ original_path_xy.T).T
# Eksperimen 2
print("Menghitung Eksperimen 2: Rotasi -> Translasi...")
path_rot_then_trans = path_rotated_only + translation_vector
#Eksperimen 3
print("Menghitung Eksperimen 3: Translasi -> Rotasi...")

# Langkah 1: Translasi
path_temp_trans = original_path_xy + translation_vector
# Langkah 2: puter
path_trans_then_rot = (rotation_matrix @ path_temp_trans.T).T

print("Menampilkan plot perbandingan...")

plt.figure(figsize=(10, 10))
plt.plot(original_path_xy[:, 0], original_path_xy[:, 1], 'bo-', label='1. Original Path')
plt.plot(path_rotated_only[:, 0], path_rotated_only[:, 1], 'ro-', label='2. Rotated Only (90°)')
plt.plot(path_rot_then_trans[:, 0], path_rot_then_trans[:, 1], 'go-', label='3. Rotate then Translate')
plt.plot(path_trans_then_rot[:, 0], path_trans_then_rot[:, 1], 'mo-', label='4. Translate then Rotate')
#spatial plot
plt.title('Comparison of Path Transformations')
plt.xlabel('X position (m)')
plt.ylabel('Y position (m)')
plt.axhline(0, color='grey', lw=0.5)
plt.axvline(0, color='grey', lw=0.5)
plt.grid(True)
plt.axis('equal')
plt.legend()
plt.show()

# temporal
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
fig.suptitle('Temporal Plots of Original Odometry Data', fontsize=16)

ax1.plot(dat_t, dat_xyyaw[:,0], color='royalblue')
ax1.set_ylabel('X position (m)')
ax1.grid(True)

ax2.plot(dat_t, dat_xyyaw[:,1], color='forestgreen')
ax2.set_ylabel('Y position (m)')
ax2.grid(True)

ax3.plot(dat_t, np.degrees(dat_xyyaw[:,2]), color='firebrick')
ax3.set_xlabel('Time (s)')
ax3.set_ylabel('Yaw (deg)')
ax3.grid(True)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()

print("Program Selesai.")