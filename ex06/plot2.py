import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from scipy.interpolate import make_interp_spline

plt.rcParams.update({
    "text.usetex": False,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
plt.style.use('seaborn-v0_8-paper')

N1 = 150
R1 = 2
l = 0.13
R2 = 50000
C = 10e-6
N2 = 150
S = 1.24e-4


H = [3.60, 4.00, 9.12, 18.4, 22.0, 24.4, 26.0, 27.2, 29.6, 31.6, 33.6, 38.8, 42.0, 47.2, 58.0, 60.2, 65.4, 76.8, 80.6, 88.8]
B = [1.00, 1.20, 2.46, 4.80, 5.60, 6.40, 6.60, 7.00, 7.60, 8.00, 8.60, 9.80, 10.4, 11.8, 14.0, 15.4, 16.0, 16.9, 17.1, 17.2]

H = [N1 / (R1 * l) * i / 1000 for i in H]
B = [R2 * C / (N2 * S) * i for i in B]

print(H)
print(B)

# Sort the data
sorted_indices = np.argsort(H)
H = np.array(H)[sorted_indices]
B = np.array(B)[sorted_indices]

# Create the scatter plot
plt.figure(figsize=(8, 6))  # Adjust figure size as needed
plt.scatter(H, B, marker='o')

# Create smooth curves
H_new = np.linspace(min(H), max(H), 300)
spl_B = make_interp_spline(H, B, k=2)
B1_smooth = spl_B(H_new)

# Plot smooth curves
plt.plot(H_new, B1_smooth)

# Add labels and title
plt.xlabel('$H$ (A/m)')
plt.ylabel('$B$ (mT)')
plt.title('Dynamic Magnetization Curve of Ferrite')


# Add a grid for better readability
plt.grid(True)

# Show Plot
plt.savefig('part1_dynamic_magnetization.pdf')
