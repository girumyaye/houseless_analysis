import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.graphics.tsaplots import plot_acf


# Your data
years = np.arange(2015, 2026)
waste_counts = [190, 433, 508, 705, 803, 603, 468, 426, 353, 528, 276]

plt.figure(figsize=(12, 6))
plt.plot(years, waste_counts, 'o-', label='Actual Data')
plt.xlabel('Year')
plt.ylabel('Waste Complaints')
plt.title('Oakland Human Waste Complaints (2013-2025)')
plt.grid(True)

coefs = np.polyfit(years - years[0], waste_counts, 2)
trend_curve = np.polyval(coefs, years - years[0])

# Plot
plt.plot(years, trend_curve, 'r--', label='Quadratic Trend')
plt.legend()
plt.show()

plot_acf(waste_counts, lags=5)
plt.title('Autocorrelation of Waste Complaints')
plt.show()