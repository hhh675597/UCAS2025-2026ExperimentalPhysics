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
# 温度$t(\si{\celsius})$ & 32.2 & 35.3 & 39.8 & 44.6 & 49.9  \\ 
# \hline
# 电阻$R_x(\si{\ohm})$ & 55.9 & 56.7 & 57.7 & 58.9 & 59.8  \\
y = np.array([55.9, 56.7, 57.7, 58.9, 59.8])
x = np.array([32.2, 35.3, 39.8, 44.6, 49.9]).reshape(-1, 1)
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
plt.title('Linear Regression of $R_x$ vs $t$')
plt.ylabel('$R_x (\\mathrm{\\Omega})$')
plt.xlabel('$t \\mathrm{(^\\circ C)}$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(35, 56, f"$R_x = {slope:.2f}t + {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part2.pdf")

