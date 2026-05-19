# visualize_data.py
# Arduino Temperature & Light Monitor - Data Visualization

import matplotlib.pyplot as plt

# PASTE YOUR CSV DATA HERE (replace this with your actual data)
data_string = """24.78,54
24.78,54
24.78,54
100.05,54
100.05,947
-40.22,54
124.98,974
29.18,960
18.91,965"""

# Parse the data
temperatures = []
light_values = []

for line in data_string.strip().split('\n'):
    if line.strip():  # skip empty lines
        temp, light = line.split(',')
        temperatures.append(float(temp))
        light_values.append(int(light))

print(f"Loaded {len(temperatures)} data points")
print(f"Temperature range: {min(temperatures):.1f}°C to {max(temperatures):.1f}°C")
print(f"Light range: {min(light_values)} to {max(light_values)}")

# Create the graph
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
fig.suptitle('Arduino Sensor Data', fontsize=14, fontweight='bold')

# Temperature plot
ax1.plot(temperatures, 'r-', marker='o', linewidth=2, markersize=4)
ax1.set_ylabel('Temperature (°C)', fontsize=12)
ax1.set_title('Temperature Over Time')
ax1.axhline(y=30, color='orange', linestyle='--', label='Hot alert (30°C)')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Light plot
ax2.plot(light_values, 'g-', marker='s', linewidth=2, markersize=4)
ax2.set_xlabel('Sample Number (every 2 seconds)', fontsize=12)
ax2.set_ylabel('Light Level (0-1023)', fontsize=12)
ax2.set_title('Light Intensity Over Time')
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('sensor_data_graph.png', dpi=150)
print("\n✅ Graph saved as 'sensor_data_graph.png'")
plt.show()