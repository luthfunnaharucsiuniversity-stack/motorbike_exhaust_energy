import numpy as np
import matplotlib.pyplot as plt

# Constants
S = 0.05  # Seebeck coefficient in V/K (example value)
R = 2.0   # Internal resistance in ohms (example value)

# Temperature range (hot-side exhaust temperatures in Celsius)
hot_side_temps = np.linspace(100, 600, 100)  # from 100°C to 600°C
cold_side_temp = 25  # Cold side temperature in Celsius (ambient temperature)

# Calculate temperature difference (ΔT)
delta_T = hot_side_temps - cold_side_temp

# Calculate voltage output (V = S × ΔT)
voltage_output = S * delta_T

# Calculate power output (P = V² / (4 × R))
power_output = (voltage_output ** 2) / (4 * R)

# Plotting the results
plt.figure(figsize=(12, 6))

# Voltage Output Plot
plt.subplot(1, 2, 1)
plt.plot(hot_side_temps, voltage_output, color='blue')
plt.title('Voltage Output of TEG')
plt.xlabel('Hot-side Temperature (°C)')
plt.ylabel('Voltage Output (V)')
plt.grid()

# Power Output Plot
plt.subplot(1, 2, 2)
plt.plot(hot_side_temps, power_output, color='green')
plt.title('Power Output of TEG')
plt.xlabel('Hot-side Temperature (°C)')
plt.ylabel('Power Output (W)')
plt.grid()

# Show plots
plt.tight_layout()
plt.show()
