import numpy as np
import matplotlib.pyplot as plt

# --- Inputs ---
v0 = 20          # Initial velocity (m/s)
angle_deg = 45   # Launch angle (degrees)
g = 9.81         # Gravity

# --- Calculations ---
angle = np.radians(angle_deg)
t_flight = 2 * v0 * np.sin(angle) / g
t = np.linspace(0, t_flight, 100)

x = v0 * np.cos(angle) * t
y = v0 * np.sin(angle) * t - 0.5 * g * t**2

max_height = (v0 * np.sin(angle))**2 / (2 * g)
max_range = v0**2 * np.sin(2 * angle) / g

print(f"Time of Flight: {t_flight:.2f} s")
print(f"Max Height: {max_height:.2f} m")
print(f"Max Range: {max_range:.2f} m")

# --- Graph ---
plt.figure(figsize=(8, 5))
plt.plot(x, y, color='#2563eb', linewidth=2.5, label='Trajectory')
plt.scatter([max_range/2], [max_height], color='red', s=80, zorder=5, label=f'Max Height: {max_height:.2f} m')
plt.title(f'Projectile Motion | v0={v0} m/s, Angle={angle_deg}°', fontsize=13, fontweight='bold')
plt.xlabel('Distance (m)')
plt.ylabel('Height (m)')
plt.grid(True, alpha=0.3)
plt.text(2, 8, f'Time of Flight: {t_flight:.2f} s\nMax Range: {max_range:.2f} m', 
         fontsize=10, bbox=dict(boxstyle="round", facecolor="white", alpha=0.9))
plt.legend()
plt.tight_layout()
plt.savefig('projectile_graph.png', dpi=150)
plt.show()