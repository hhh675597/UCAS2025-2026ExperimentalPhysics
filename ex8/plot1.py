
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
44.4 & 30 & 50.6 & 30 \\
\hline
37.1 & 25 & 42.3 & 25 \\
\hline
30.0 & 20 & 34.0 & 20 \\
\hline
22.3 & 15 & 25.8 & 15 \\
\hline
15.2 & 10 & 17.4 & 10 \\
\hline
7.7 & 5 & 8.2 & 5 \\
\hline
0 & 0 & 0 & 0 \\
\hline
-6.8 & -5 & -8.9 & -5 \\
\hline
-14.3 & -10 & -16.8 & -10 \\
\hline
-21.5 & -15 & -25.5 & -15 \\
\hline
-29.0 & -20 & -34.3 & -20 \\
\hline
-36.2 & -25 & -42.5 & -25 \\
\hline
-43.8 & -30 & -51.1 & -30 \\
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

# temp = extract_number(data, 0)
# data_measure = extract_number(data, -2)
# data_std = extract_number(data, -1)

# relative_err = (np.abs(np.array(data_measure) - np.array(data_std)) / np.array(data_std)).tolist()
# print("Relative errors:", relative_err)

D_600 = extract_number(data, pos=1)
U_600 = extract_number(data, pos=0)
D_700 = extract_number(data, pos=-1)
U_700 = extract_number(data, pos=-2)

from sklearn.linear_model import LinearRegression
y1 = np.array(D_600)
x1 = np.array(U_600).reshape(-1, 1)
model1 = LinearRegression()
model1.fit(x1, y1)
slope1 = model1.coef_[0]
intercept1 = model1.intercept_
print(f"Slope: {slope1}")

y2 = np.array(D_700)
x2 = np.array(U_700).reshape(-1, 1)
model2 = LinearRegression()
model2.fit(x2, y2)
slope2 = model2.coef_[0]
intercept2 = model2.intercept_
print(f"Slope: {slope2}")

r1_squared = model1.score(x1, y1)

# Generate predictions
y1_pred = model1.predict(x1)

# Get the R^2 value
r2_squared = model2.score(x2, y2)

# Generate predictions
y2_pred = model2.predict(x2)

# Plotting
plt.scatter(x1, y1, color='red', label='Data Points')
plt.plot(x1, y1_pred, color='blue', label='Linear Regression Line Under $U_2 = 600 \\mathrm{V}$')
plt.scatter(x2, y2, color='orange', label='Data Points')
plt.plot(x2, y2_pred, color='yellow', label='Linear Regression Line Under $U_2 = 700 \\mathrm{V}$')
plt.title('Linear Regression of $D$ vs $U_d$')
plt.ylabel('$D \\mathrm{(mm)}$')
plt.xlabel('$U_d \\mathrm{(V)}$')
plt.legend()
plt.grid()



# Add the equation of the line
plt.text(-15, -15, f"$D = {slope1:.2f}U_d + {intercept1:.2f}$, $R^2 = {r1_squared:.2f}$, $U_2=600\mathrm{{V}}$", fontsize=12)
plt.text(-15, -25, f"$D = {slope2:.2f}U_d + {intercept2:.2f}$, $R^2 = {r2_squared:.2f}$, $U_2=700\mathrm{{V}}$", fontsize=12)
plt.savefig("Figs/part1_X.pdf")