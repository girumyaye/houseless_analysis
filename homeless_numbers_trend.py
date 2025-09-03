import pandas as pd

data = {
    'Year': [2015, 2017, 2019, 2022, 2024],
    'County_Sheltered': [1643, 1766, 1710, 2612, 3107],
    'County_Unsheltered': [2397, 3863, 6312, 7135, 6343],
    'Oakland_Total': [2190, 2761, 4071, 5055, 5485],
    'County_Total': [4040, 5629, 8022, 9747, 9450]
}
df = pd.DataFrame(data)

# Maximum possible Oakland unsheltered (all Oakland homeless are unsheltered)
df['Oakland_Unsheltered_Max'] = df[['Oakland_Total', 'County_Unsheltered']].min(axis=1)

# Minimum possible Oakland unsheltered
df['Oakland_Unsheltered_Min'] = (df['Oakland_Total'] - df['County_Sheltered']).clip(lower=0)

# Proportional estimate
df['Oakland_Unsheltered_Est'] = (df['County_Unsheltered'] * (df['Oakland_Total'] / df['County_Total'])).round()

# Non-Oakland sheltered
df['NonOakland_Sheltered'] = df['County_Sheltered'] - (df['Oakland_Total'] - df['Oakland_Unsheltered_Est']).clip(lower=0)

# Non-Oakland unsheltered
df['NonOakland_Unsheltered'] = df['County_Unsheltered'] - df['Oakland_Unsheltered_Est']

print(df[['Year', 
          'Oakland_Unsheltered_Min', 
          'Oakland_Unsheltered_Est', 
          'Oakland_Unsheltered_Max']])

