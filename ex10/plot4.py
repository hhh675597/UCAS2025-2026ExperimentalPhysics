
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
        0.79 & 0.01 \\
        \hline
        0.88 & 0.02 \\
        \hline
        0.99 & 0.06 \\
        \hline
        1.10 & 0.13 \\
        \hline
        1.19 & 0.22 \\
        \hline
        1.30 & 0.38 \\
        \hline
        1.43 & 0.60 \\
        \hline
        1.50 & 0.72 \\
        \hline
        1.59 & 0.90 \\
        \hline
        1.71 & 1.13 \\
        \hline
        1.80 & 1.30 \\
        \hline
        1.95 & 1.58 \\
        \hline
        2.07 & 1.79 \\
        \hline
        2.13 & 1.88 \\
        \hline
        2.32 & 2.18 \\
        \hline
        2.40 & 2.31 \\
        \hline
        2.49 & 2.44 \\
        \hline
        2.61 & 2.62 \\
        \hline
        2.72 & 2.76 \\
        \hline
        2.84 & 2.92 \\
        \hline
        2.92 & 3.02 \\
        \hline
        3.04 & 3.17 \\
        \hline
        3.12 & 3.25 \\
        \hline
        3.21 & 3.35 \\
        \hline
        3.33 & 3.47 \\
        \hline
        3.41 & 3.55 \\
        \hline
        3.51 & 3.64 \\
        \hline
        3.61 & 3.72 \\
        \hline
        3.73 & 3.80 \\
        \hline
        3.83 & 3.87 \\
        \hline
        3.95 & 3.99 \\
        \hline
        4.16 & 4.07 \\
        \hline
        4.48 & 4.24 \\
        \hline
        4.61 & 4.30 \\
        \hline
        4.74 & 4.36 \\
        \hline
        4.87 & 4.41 \\
        \hline
        5.05 & 4.48 \\
        \hline
        5.18 & 4.52 \\
        \hline
        5.45 & 4.60 \\
        \hline
        5.64 & 4.60 \\
        \hline
        5.80 & 4.69 \\
        \hline
        6.05 & 4.76 \\
        \hline
        6.24 & 4.80 \\
        \hline
        6.38 & 4.83 \\
        \hline
        6.54 & 4.86 \\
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
x = np.log(x / P0).reshape(-1, 1)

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
plt.title(r'Linear Regression of $U_{oc}$ vs $\log \frac{P}{P_0}$')
plt.ylabel(r'$U_{oc}$')
plt.xlabel(r'$\log \frac{P}{P_0}$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(-1, 0, rf"$U_{{oc}} = {slope:.2f}\log \frac{{P}}{{P_0}} + {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part4_Uoc-logP.pdf")
