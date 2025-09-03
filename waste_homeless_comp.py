import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

# Load the data (replace with your actual file paths)
waste_data = {
    'Year': [2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025],
    'Waste_Count': [62, 137, 190, 433, 508, 705, 803, 603, 468, 426, 353, 528, 276]
}

homeless_data = {
    'Year': [2015, 2017, 2019, 2022, 2024],
    'Unsheltered_Oakland': [1299, 1895, 3203, 3700, 3682]
}

# Convert to DataFrames
df_waste = pd.DataFrame(waste_data)
df_homeless = pd.DataFrame(homeless_data)

# Interpolate missing years in homelessness data (linear interpolation)
all_years = pd.DataFrame({'Year': range(2013, 2026)})
df_homeless = all_years.merge(df_homeless, on='Year', how='left')
df_homeless['Unsheltered_Oakland'] = df_homeless['Unsheltered_Oakland'].interpolate(method='linear')

# Merge the datasets
df_merged = df_waste.merge(df_homeless, on='Year', how='left')

# Drop rows with NaN values before calculating correlation
df_clean = df_merged.dropna()

# Calculate correlation
correlation, p_value = stats.pearsonr(df_clean['Waste_Count'], df_clean['Unsheltered_Oakland'])
print(f"Pearson Correlation: {correlation:.3f}")
print(f"P-value: {p_value:.3f}")

# Plotting
plt.figure(figsize=(10, 6))

# Plot Waste Counts
plt.plot(df_clean['Year'], df_clean['Waste_Count'], 
         marker='o', label='Human Waste Complaints', color='red')

# Plot Homelessness Data
plt.plot(df_clean['Year'], df_clean['Unsheltered_Oakland'], 
         marker='s', label='Alameda Homelessness Count[Unsheltered]', color='blue')

# Labels and title
plt.xlabel('Year')
plt.ylabel('Count')
plt.title('Oakland Human Waste Complaints vs. Unsheltered Oakland Homelessness (2013-2025)')
plt.legend()
plt.grid(True)

# Annotate correlation
plt.text(2013, 8000, f'Pearson r = {correlation:.2f}\n(p = {p_value:.3f})',
         bbox=dict(facecolor='white', alpha=0.8))

plt.tight_layout()
plt.show()