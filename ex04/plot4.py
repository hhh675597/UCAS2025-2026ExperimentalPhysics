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

# Data Preparation
a_values = np.array([10, 15, 20, 25, 30])




e_k_values = np.array([0.253, 0.241, 0.213, 0.169, 0.111])
e_p_values = np.array([0.018, 0.040, 0.071, 0.112, 0.161])
e_values = np.array([0.271, 0.281, 0.284, 0.281, 0.272])

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(a_values, e_k_values, marker='o', label='$E_k$ (J)', color='blue', alpha=0.7)
plt.plot(a_values, e_p_values, marker='o', label='$E_p$ (J)', color='orange', alpha=0.7)
plt.plot(a_values, e_values, marker='o', label='$E$ (J)', color='green', alpha=0.7)

# Customize the plot
plt.xlabel('$A$ (cm)')
plt.ylabel('Energy (J)')
plt.grid(True)
plt.legend()

plt.savefig("Figs/part1_E.pdf")


