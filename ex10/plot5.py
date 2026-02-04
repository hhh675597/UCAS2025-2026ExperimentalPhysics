
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import re
import scipy
from scipy.optimize import curve_fit

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
plt.style.use('seaborn-v0_8-paper')

data = """
        \hline
        1.99 & 0.2 \\
        \hline
        2.57 & 0.7 \\
        \hline
        3.00 & 1.4 \\
        \hline
        3.53 & 2.6 \\
        \hline
        4.04 & 4.3 \\
        \hline
        4.50 & 6.2 \\
        \hline
        5.01 & 8.8 \\
        \hline
        5.53 & 12.0 \\
        \hline
        6.02 & 15.6 \\
        \hline
        6.55 & 20.1 \\
        \hline
"""

def extract_number(s, pos=0):
    y_list = []
    for line in s.strip().split('\n'):
        if '&' not in line:
            continue
        parts = line.split('&')
        cell = parts[pos]
        match = re.search(r'([-+]?\d*\.?\d+)', cell)
        if match:
            y_list.append(float(match.group(1)))
    return y_list

x_list = extract_number(data, pos=0)
y_list = extract_number(data, pos=-1)

x = 0.65 * np.array(x_list) ** 2.77
y = np.array(y_list)

P0 = x[len(x) // 2]
print("P0 =", P0)
x = (x / P0).reshape(-1, 1)

from sklearn.linear_model import LinearRegression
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
plt.title(r'Linear Regression of $U_{sc}$ vs $\frac{P}{P_0}$')
plt.ylabel(r'$I_{sc}$')
plt.xlabel(r'$\frac{P}{P_0}$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(1.0, 0, rf"$I_{{sc}} = {slope:.2f}\frac{{P}}{{P_0}} + {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part5_IscvsP.pdf")