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
y = np.array([1973.9, 1744.8, 1383.8, 1183.6, 945.8])
x = np.array([32.0, 34.9, 40.5, 44.6, 50.4]).reshape(-1, 1)
# 温度$t(\si{\celsius})$ & 32.0 & 34.9 & 40.5 & 44.6 & 50.4  \\ 
# \hline
# 电阻$R_x(\si{\ohm})$ & 1973.9 & 1744.8 & 1383.8 & 1183.6 & 945.8  \\

y = np.log(y)
x = 1 / (x + 273)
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
plt.title('Linear Regression of $\\log R_T$ vs $1/t$')
plt.ylabel('$\\log R_T$ ')
plt.xlabel('$1/t \\mathrm{(K^{-1})}$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(0.003156, 6.95, f"$\\log R_T = {slope:.2f} \\cdot 1/t+ {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part3.pdf")

