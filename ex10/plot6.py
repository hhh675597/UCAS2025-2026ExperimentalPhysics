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

data1 = """
                \hline
        0.50 & 0.2 \\
        \hline
        0.99 & 0.2 \\
        \hline
        1.50 & 0.2 \\
        \hline
        2.00 & 0.3 \\
        \hline
        2.50 & 0.3 \\
        \hline
        3.00 & 0.3 \\
        \hline
        3.50 & 0.3 \\
        \hline
        4.00 & 0.3 \\
        \hline
        4.51 & 0.3 \\
        \hline
        5.00 & 0.3 \\
        \hline
        5.50 & 0.3 \\
        \hline
        6.00 & 0.4 \\
        \hline
        6.50 & 0.4 \\
        \hline
"""

data2 = """"
        \hline
        0.00 & 1.4 \\
        \hline
        0.49 & 1.4 \\
        \hline
        1.00 & 1.4 \\
        \hline
        1.50 & 1.5 \\
        \hline
        2.00 & 1.5 \\
        \hline
        2.49 & 1.6 \\
        \hline
        2.98 & 1.6 \\
        \hline
        3.50 & 1.7 \\
        \hline
        3.99 & 1.7 \\
        \hline
        4.49 & 1.7 \\
        \hline
        5.00 & 1.7 \\
        \hline
        5.50 & 1.8 \\
        \hline
        5.99 & 1.8 \\
        \hline
        6.50 & 1.8 \\
        \hline
"""

data3 = """"
        \hline
        0.00 & 4.3 \\
        \hline
        0.48 & 4.4 \\
        \hline
        0.99 & 4.5 \\
        \hline
        1.51 & 4.5 \\
        \hline
        2.00 & 4.6 \\
        \hline
        2.52 & 4.7 \\
        \hline
        2.98 & 4.8 \\
        \hline
        3.51 & 4.9 \\
        \hline
        3.99 & 5.1 \\
        \hline
        4.48 & 5.2 \\
        \hline
        5.01 & 5.2 \\
        \hline
        5.50 & 5.3 \\
        \hline
        5.99 & 5.3 \\
        \hline
        6.49 & 5.4 \\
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

x1_list = extract_number(data1, pos=0)
y1_list = extract_number(data1, pos=-1)

x1 = np.array(x1_list) - np.array(y1_list) * 1e-3
y1 = np.array(y1_list) * 1e-1

x2_list = extract_number(data2, pos=0)
y2_list = extract_number(data2, pos=-1)

x2 = np.array(x2_list) - np.array(y2_list) * 1e-3
y2 = np.array(y2_list) * 1e-1

x3_list = extract_number(data3, pos=0)
y3_list = extract_number(data3, pos=-1)

x3 = np.array(x3_list) - np.array(y3_list) * 1e-3
y3 = np.array(y3_list) * 1e-1



# plt.figure(figsize=(8, 6))
# plt.plot(R_Load, P_out, marker='o', linestyle='-', color='blue', markersize=5, label='$P_{out}$')
# plt.xlabel(r'$R_{Load}$ (k$\Omega$)')
# plt.ylabel(r'$P_{out}$ (mW)')
# plt.title(r'$P_{out}$ vs $R_{Load}$')
# plt.legend()
# plt.grid(True)
# plt.savefig('Figs/part2_PvsR.pdf')

plt.figure(figsize=(8, 6))
plt.plot(x3, y3, marker='o', linestyle='-', color="#1f21b4", markersize=5, label='$U_0=4\\mathrm{V}$')
plt.plot(x2, y2, marker='o', linestyle='-', color="#27c2e1", markersize=5, label='$U_0=3\\mathrm{V}$')
plt.plot(x1, y1, marker='o', linestyle='-', color="#00ff3c", markersize=5, label='$U_0=2\\mathrm{V}$')
plt.ylabel(r'$I$ (mA)')
plt.xlabel(r'$U$ (V)')
plt.title(r'$I$-$U$ Characteristic Curve')
plt.legend()
plt.grid(True)
plt.savefig('Figs/part6_IvsU.pdf')

# Pm_idx = np.argmax(P_out)
# Pm = P_out[Pm_idx]
# Um = x[Pm_idx]
# Im = y[Pm_idx]
# Rm = R_Load[Pm_idx]
# print(f"Maximum Power Pm: {Pm:.2f} mW at Um: {Um:.2f} V, Im: {Im:.2f} mA, Rm: {Rm:.2f} kOhm")

# Isc = y[0]  # Short-circuit current (U=0)
# Uoc = x[-1] # Open-circuit voltage (I=0)
# FF = Pm / (Isc * Uoc)
# print(f"Isc: {Isc:.2f} mA, Uoc: {Uoc:.2f} V, Fill Factor FF: {FF:.4f}")