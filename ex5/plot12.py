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
y = np.array([1.37, 2.07, 2.80, 3.47, 4.17, 4.87, 5.58, 6.27, 6.98, 7.67, 8.37]) # U
x = np.array([20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]).reshape(-1, 1)

for i in range(len(x)):
    y[i] = 2.926 / x[i] * y[i]  # B  

import json
with open("part2_B-f.json", "w", encoding="utf-8") as f:
    json.dump({"B-f": y.tolist()}, f, ensure_ascii=False, indent=2)

plt.scatter(x, y, color='blue', label='Data Points')
plt.ylim(0.19, 0.21)
plt.title('$B$ vs $f$')
plt.ylabel('$B(\mathrm{mT})$')
plt.xlabel('$f(\mathrm{Hz})$')
plt.legend()
plt.grid()

# Restrict the height of the plot

plt.savefig("Figs/part2_B-f.pdf")

