import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from scipy.interpolate import make_interp_spline

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
plt.style.use('seaborn-v0_8-paper')



I1 = [599.8, 541.8, 480.3, 420.2, 359.6, 300.0, 240.9, 179.4, 117.8, 58.6, 0.7, -58.3, -118.7, -179.8, -238.0, -298.5, -359.4, -419.2, -479.9, -540.2, -600.0]
I2 = [-600.0, -532.0, -485.0, -424.9, -363.4, -303.9, -242.1, -182.0, -124.6, -60.3, 0.0, 60.4, 125.2, 181.1, 239.3, 303.9, 365.7, 428.3, 482.1, 552.1, 611.0]

B1 = [343.2, 334.7, 325.0, 313.4, 298.2, 278.5, 252.3, 217.3, 176.0, 132.5, 87.5, 40.1, -9.5, -60.3, -105.9, -152.1, -200.5, -245.7, -287.8, -325.6, -357.7]
B2 = [-357.7, -348.3, -340.7, -329.2, -314.1, -294.5, -267.3, -233.1, -194.5, -147.1, -100.0, -50.9, 2.9, 50.3, 98.1, 149.5, 197.1, 242.6, 278.7, 319.4, 347.9]

l_bar = 0.240
l_g = 2e-3
N = 2e3
mu_0 = 1.2566370614e-6
H1 = []
H1_ori = []

for i in range(len(B1)):
    H_i = N * I1[i] / l_bar - l_g * B1[i] / mu_0 / l_bar
    H1.append(H_i * 1e-3)
    H1_ori.append(N * I1[i] / l_bar * 1e-3)

H2 = []
H2_ori = []
for i in range(len(B2)):
    H_i = N * I2[i] / l_bar - l_g * B2[i] / mu_0 / l_bar
    H2.append(H_i * 1e-3)
    H2_ori.append(N * I2[i] / l_bar * 1e-3)

import json
with open("part2_original_H_mold.json", "w", encoding="utf-8") as f:
    json.dump({"H1_original": H1_ori, "H2_original": H2_ori}, f, ensure_ascii=False, indent=2)

with open("part2_corrected_H_mold.json", "w", encoding="utf-8") as f:
    json.dump({"H1": H1, "H2": H2}, f, ensure_ascii=False, indent=2)

# Sort the data
sorted_indices = np.argsort(H1)
H1 = np.array(H1)[sorted_indices]
B1 = np.array(B1)[sorted_indices]

sorted_indices = np.argsort(H2)
H2 = np.array(H2)[sorted_indices]
B2 = np.array(B2)[sorted_indices]

# Create the scatter plot
plt.figure(figsize=(8, 6))  # Adjust figure size as needed
plt.scatter(H1, B1, color='blue')
plt.scatter(H2, B2, color='orange')

# Create smooth curves
H1_new = np.linspace(min(H1), max(H1), 300)
spl_B1 = make_interp_spline(H1, B1, k=1)
B1_smooth = spl_B1(H1_new)

H2_new = np.linspace(min(H2), max(H2), 300)
spl_B2 = make_interp_spline(H2, B2, k=1)
B2_smooth = spl_B2(H2_new)


# Plot smooth curves
plt.plot(H1_new, B1_smooth, color='blue')
plt.plot(H2_new, B2_smooth, color='orange')

# Add labels and title
plt.xlabel('$H$ (A/m)')
plt.ylabel('$B$ (mT)')

plt.title('The Hysteresis Loop of a Mold Steel Sample')


# Add a grid for better readability
plt.grid(True)

# Show Plot
plt.savefig('part2_mold_steel.pdf')


