import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

# Load the data
waste_data = {
    'Year': [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025],
    'Waste_Count': [190, 433, 508, 705, 803, 603, 468, 426, 353, 528, 276]
}

homeless_data = {
    'Year': [2015, 2017, 2019, 2022, 2024],
    'Overall': [4040, 5629, 8022, 9747, 9450],
    'Number_Oakland': [2190, 2761, 4071, 5055, 5485]
}

# Convert to DataFrames
df_waste = pd.DataFrame(waste_data)
df_homeless = pd.DataFrame(homeless_data)

# Create complete year range (2015-2025)
all_years = pd.DataFrame({'Year': range(2015, 2026)})

# Merge and interpolate homelessness data
df_homeless = all_years.merge(df_homeless, on='Year', how='left')
df_homeless['Overall'] = df_homeless['Overall'].interpolate(method='linear')
df_homeless['Number_Oakland'] = df_homeless['Number_Oakland'].interpolate(method='linear')

# Merge with waste data
df_merged = df_waste.merge(df_homeless, on='Year', how='left')

# Drop rows with NaN values for correlation calculation
df_clean = df_merged.dropna()

# Calculate correlation - using Oakland-specific data for better comparison
correlation, p_value = stats.pearsonr(df_clean['Waste_Count'], df_clean['Number_Oakland'])
print(f"Pearson Correlation (Oakland): {correlation:.3f}")
print(f"P-value: {p_value:.3f}")

# Plotting
plt.figure(figsize=(12, 6))

# Primary axis - Waste Counts
ax1 = plt.gca()
ax1.plot(df_merged['Year'], df_merged['Waste_Count'], 
         marker='o', label='Human Waste Complaints', color='red')
ax1.set_xlabel('Year')
ax1.set_ylabel('Waste Complaints', color='red')
ax1.tick_params(axis='y', labelcolor='red')

# Secondary axis - Homelessness
ax2 = ax1.twinx()
ax2.plot(df_merged['Year'], df_merged['Number_Oakland'], 
         marker='s', label='Oakland Homelessness', color='blue')
ax2.set_ylabel('Homelessness Count', color='blue')
ax2.tick_params(axis='y', labelcolor='blue')

# Title and legend
plt.title('Oakland Human Waste Complaints vs. Homelessness (2015-2025)')
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

# Annotate correlation
plt.text(2015, 5000, f'Pearson r = {correlation:.2f}\n(p = {p_value:.3f})', 
         bbox=dict(facecolor='white', alpha=0.8))

plt.grid(True)
plt.tight_layout()
plt.show()