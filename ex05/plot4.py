import numpy as np
import matplotlib.pyplot as plt
import matplotlib

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})

plt.figure(figsize=(8, 4))

matplotlib.rcParams['mathtext.fontset'] = 'stix'
# Data
y = np.array([43.6, 77.1, 134.2, 144.3, 144.9, 144.8, 144.8, 144.8, 144.7, 144.6, 144.6, 144.5, 144.5, 144.4])
x = np.array([42, 40, 38, 36, 34, 32, 30, 28, 26, 24, 22, 20, 18, 16]).reshape(-1, 1)
x = x * 1e-3
plt.scatter(x, y, color='blue', label='Data Points')
plt.title('$B$ vs $X$')
plt.ylabel('$B(\mathrm{mT})$')
plt.xlabel('$X(\mathrm{mm})$')
plt.legend(loc='lower left')
plt.grid()

# Restrict the height of the plot

plt.savefig("Figs/part1_B-X.pdf")


