# 计算材料的 K_H 常数并绘制 V_H 对 I_S B 的线性回归图
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import matplotlib

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
# Data
y = np.array([0.0, 13.3, 26.5, 39.6, 52.8, 66.0, 79.3])
x = np.array([0.0, 36.7, 72.8, 108.6, 144.5, 180.5, 217.0]).reshape(-1, 1)
x = x * 1e-3
# Perform linear regression
model = LinearRegression()
model.fit(x, y)
# Get the slope and intercept of the line best fit
slope = model.coef_[0]
intercept = model.intercept_
print(f"Slope: {slope}")

# Get the R^2 value
r_squared = model.score(x, y)

# Generate predictions
y_pred = model.predict(x)

# Plotting
plt.scatter(x, y, color='blue', label='Data Points')
plt.plot(x, y_pred, color='red', label='Linear Regression Line')
plt.title('Linear Regression of $V_H$ vs $I_S B$')
plt.ylabel('$V_H(\mathrm{mV})$')
plt.xlabel('$I_S B(\mathrm{mA \cdot T})$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(0, 65, f"$V_H = {slope:.2f}I_S B {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part1_V_H-ISB.pdf")

