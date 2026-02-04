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
        1.45 & 0.1 \\
        \hline
        1.61 & 0.2 \\
        \hline
        1.72 & 0.4 \\
        \hline
        1.82 & 0.6 \\
        \hline
        1.94 & 1.0 \\
        \hline
        2.00 & 1.2 \\
        \hline
        2.11 & 1.6 \\
        \hline
        2.23 & 2.2 \\
        \hline
        2.31 & 2.7 \\
        \hline
        2.39 & 3.2 \\
        \hline
        2.52 & 4.1 \\
        \hline
        2.63 & 5.0 \\
        \hline
        2.70 & 5.6 \\
        \hline
        2.79 & 6.7 \\
        \hline
        2.92 & 8.1 \\
        \hline
        3.03 & 9.5 \\
        \hline
        3.17 & 11.6 \\
        \hline
        3.27 & 13.1 \\
        \hline 
        3.39 & 15.3 \\
        \hline
        3.53 & 18.1 \\
        \hline
        3.68 & 21.3 \\
        \hline
        3.85 & 25.0 \\
        \hline
        3.97 & 28.1 \\
        \hline
        4.12 & 32.4 \\
        \hline
        4.25 & 36.1 \\
        \hline
        4.33 & 38.5 \\
        \hline
        4.43 & 38.5 \\
        \hline
        4.59 & 47.6 \\
        \hline
        4.70 & 50.7 \\
        \hline
        4.82 & 55.5 \\
        \hline
        4.95 & 60.1 \\
        \hline
        5.00 & 61.9 \\
        \hline
        5.13 & 66.6 \\
        \hline
        5.28 & 71.5 \\
        \hline
        5.39 & 75.4 \\
        \hline
        5.55 & 79.9 \\
        \hline
        5.66 & 83.4 \\
        \hline
        5.79 & 87.2 \\
        \hline
        5.90 & 90.7 \\
        \hline
        6.13 & 97.5 \\
        \hline
        6.21 & 99.7 \\
        \hline
        6.33 & 103.4 \\
        \hline
        6.42 & 105.8 \\
        \hline
        6.51 & 108.8 \\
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

x = np.array(x_list)
y = np.array(y_list)

def power_law(x, a, b):
    return a * x**(b + 1)

popt, pcov = curve_fit(power_law, x, y)
a_fit, b_fit = popt
x_fit = np.linspace(min(x), max(x), 100)
y_fit = power_law(x_fit, a_fit, b_fit)
plt.figure(figsize=(8, 6))
plt.scatter(x, y, color='blue', label='data point')
plt.plot(x_fit, y_fit, color='red', label=f'fit: $y = {a_fit:.2f} x^{{{b_fit + 1:.2f}}}$')


R2 = 1 - (np.sum((y - power_law(x, *popt))**2) / np.sum((y - np.mean(y))**2))

plt.text(0.05, 0.95, f'$R^2 = {R2:.4f}$', transform=plt.gca().transAxes, verticalalignment='top')
plt.xlabel('Voltage (V)')
plt.ylabel('Power (mW)')
plt.title('Power vs Voltage with Power-Law Fit')
plt.legend()
plt.grid(True, which="both", ls="--")
plt.savefig('Figs/part3_PvsU.pdf', dpi=300)