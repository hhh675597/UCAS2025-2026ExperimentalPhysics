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
# 温度$t(\si{\celsius})$  & 31.8  & 35.4  & 39.5  & 44.6  & 49.7   \\ 
# \hline
# 电动势$E_x(\si{\milli\volt})$ & 1.038 & 1.156 & 1.302 & 1.524 & 1.644  \\
y = np.array([1.038, 1.156, 1.302, 1.524, 1.644])
x = np.array([31.8, 35.4, 39.5, 44.6, 49.7]).reshape(-1, 1)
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
plt.title('Linear Regression of $E_x$ vs $t$')
plt.ylabel('$E_x (\\mathrm{mV})$')
plt.xlabel('$t \\mathrm{(^\\circ C)}$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(38, 1.1, f"$E_x = {slope:.2f}t + {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part1.pdf")

