import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import matplotlib

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
plt.style.use('seaborn-v0_8-paper')

# Data
y = np.array([1547.57, 1590.22, 1633.95, 1674.79, 1718.08]) # T
x = np.array([215.18, 227.53, 240.12, 252.65, 265.09]).reshape(-1, 1) # m
y = y / 1000
x = x / 1000
y = y * y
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
plt.scatter(x, y, color='blue', alpha=0.7,  label='Data Points')
plt.plot(x, y_pred, color='purple', alpha = 0.7, label='Linear Regression Line')
plt.title('Linear Regression (Least Squares Method) of $T^2$ vs $m$')
plt.ylabel('$T^2 (\\mathrm{s^2})$')
plt.xlabel('$m (\\mathrm{kg})$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(0.235, 2.55, f"$T^2 = {slope:.2f}m + {intercept:.4f}$, $R^2 = {r_squared:.2f}$", fontsize=12)
print(f"Slope: {slope}, Intercept: {intercept}, R^2: {r_squared}")
plt.savefig("Figs/part1_T2-m.pdf")


