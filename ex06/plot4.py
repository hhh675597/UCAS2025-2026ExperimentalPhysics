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

I = [0, 34.6, 60.6, 89.6, 118.4, 149.5, 183.6, 208.3, 236.0, 270.2, 300.2, 335.1, 359.1, 387.0, 420.6, 449.7, 479.8, 510.8, 539.4, 569.7, 599.8]
B = [0, 7.1, 13.2, 20.4, 31.3, 52.9, 77.7, 95.7, 116.2, 141.5, 163.4, 188.3, 204.8, 223.8, 246.2, 264.8, 282.9, 300.3, 315.2, 329.8, 343.2]

l_bar = 0.240
l_g = 2e-3
N = 2e3
mu_0 = 1.2566370614e-6
H = []
H_ori = []

for i in range(len(B)):
    H_i = N * I[i] / l_bar - l_g * B[i] / mu_0 / l_bar
    H.append(H_i * 1e-3)
    H_ori.append(N * I[i] / l_bar * 1e-3)
    
# Sort the data
sorted_indices = np.argsort(I)
H = np.array(H)[sorted_indices]
I = np.array(I)[sorted_indices]

# Create the scatter plot
plt.figure(figsize=(8, 6))  # Adjust figure size as needed
plt.scatter(I, H, marker='o')

# Create smooth curves
I_new = np.linspace(min(I), max(I), 300)
spl_H = make_interp_spline(I, H, k=2)
H_smooth = spl_H(I_new)

# Plot smooth curves
plt.plot(I_new, H_smooth)

# Add labels and title
plt.xlabel('$I$ (mA)')
plt.ylabel('$H$ (mT)')

plt.title('The Starting Magnetization Curve of a Mold Steel Sample')


# Add a grid for better readability
plt.grid(True)

# Show Plot
plt.savefig('part2_starting_magnetization.pdf')

import json

with open("part2_original_H.json", "w", encoding="utf-8") as f:
    json.dump({"original": H_ori}, f, ensure_ascii=False, indent=2)

with open("part2_corrected_H.json", "w", encoding="utf-8") as f:
    json.dump({"H": H.tolist()}, f, ensure_ascii=False, indent=2)