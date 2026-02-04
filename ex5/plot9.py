# 亥姆霍兹线圈磁场径向分布测量数据记录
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
y = np.array([8.35, 8.39, 8.41, 8.43, 8.43, 8.43, 8.44, 8.43, 8.43, 8.43, 8.43, 8.43, 8.41, 8.39, 8.35]) # U
x = np.array([-35, -30, -25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35]).reshape(-1, 1)
x = x * 1e-3
y = 2.926 / 120 * y

import json
with open("part2_B-X-axis-Helmholtz.json", "w", encoding="utf-8") as f:
    json.dump({"theoretical": y.tolist()}, f, ensure_ascii=False, indent=2)

plt.scatter(x, y, color='blue', label='Data Points')
plt.ylim(0.20, 0.22)
plt.title('$B$ vs $X$')
plt.ylabel('$B(\mathrm{mT})$')
plt.xlabel('$X(\mathrm{mm})$')
plt.legend()
plt.grid()

# Restrict the height of the plot

plt.savefig("Figs/part2_B-X-axis-Helmholtz.pdf")


