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
        0.01 & 16.3 & 1.63 \\
        \hline
        1.55 & 16.0 & 1.60 \\
        \hline
        2.74 & 15.8 & 1.58 \\
        \hline
        3.26 & 15.7 & 1.57 \\
        \hline
        3.41 & 15.7 & 1.57 \\
        \hline
        3.50 & 15.7 & 1.57 \\
        \hline
        3.60 & 15.6 & 1.56 \\
        \hline
        3.74 & 15.6 & 1.56 \\
        \hline
        3.81 & 15.3 & 1.53 \\
        \hline
        3.83 & 15.5 & 1.55 \\
        \hline
        3.99 & 14.4 & 1.44 \\
        \hline
        4.23 & 13.2 & 1.32 \\
        \hline
        4.28 & 11.6 & 1.16 \\
        \hline
        4.50 & 9.5 & 0.95 \\
        \hline
        4.60 & 7.2 & 0.72 \\
        \hline
        4.61 & 6.8 & 0.68 \\
        \hline
        4.66 & 5.5 & 0.55 \\
        \hline
        4.67 & 5.2 & 0.52 \\
        \hline
        4.70 & 4.1 & 0.41 \\
        \hline
        4.72 & 3.3 & 0.33 \\
        \hline
        4.74 & 2.8 & 0.28 \\
        \hline
        4.76 & 2.0 & 0.20 \\
        \hline
        4.77 & 1.7 & 0.17 \\
        \hline
        4.78 & 1.3 & 0.13 \\
        \hline
        4.78 & 0.8 & 0.08 \\
        \hline
        4.79 & 0.4 & 0.04 \\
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

R_Load = x / y # V / mA = k Ohm
P_out = x * y  # V * mA = mW

plt.figure(figsize=(8, 6))
plt.plot(R_Load, P_out, marker='o', linestyle='-', color='blue', markersize=5, label='$P_{out}$')
plt.xlabel(r'$R_{Load}$ (k$\Omega$)')
plt.ylabel(r'$P_{out}$ (mW)')
plt.title(r'$P_{out}$ vs $R_{Load}$')
plt.legend()
plt.grid(True)
plt.savefig('Figs/part2_PvsR.pdf')

plt.figure(figsize=(8, 6))
plt.plot(y, x, marker='o', linestyle='-', color='red', markersize=5, label='$I$-$U$ Curve')
plt.xlabel(r'$I$ (mA)')
plt.ylabel(r'$U$ (V)')
plt.title(r'$I$-$U$ Characteristic Curve')
plt.legend()
plt.grid(True)
plt.savefig('Figs/part2_IvsU.pdf')

Pm_idx = np.argmax(P_out)
Pm = P_out[Pm_idx]
Um = x[Pm_idx]
Im = y[Pm_idx]
Rm = R_Load[Pm_idx]
print(f"Maximum Power Pm: {Pm:.2f} mW at Um: {Um:.2f} V, Im: {Im:.2f} mA, Rm: {Rm:.2f} kOhm")

Isc = y[0]  # Short-circuit current (U=0)
Uoc = x[-1] # Open-circuit voltage (I=0)
FF = Pm / (Isc * Uoc)
print(f"Isc: {Isc:.2f} mA, Uoc: {Uoc:.2f} V, Fill Factor FF: {FF:.4f}")