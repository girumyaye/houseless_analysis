import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
import contextily as ctx
from matplotlib.patches import Patch

# Your CCD data
ccd_data = {
    '1': 657,
    '2': 826,
    '3': 2135,
    '4': 188,
    '5': 520,
    '6': 423,
    '7': 670
}

# Load shapefile
gdf = gpd.read_file('/Users/gyaye/Downloads/City_of_Oakland_Council_Districts/City_of_Oakland_Council_Districts.shp')

# Verify columns and district names
print("Available columns:", gdf.columns.tolist())
print("Unique district names:", gdf['NAME'].unique())

# Calculate percentages
total_requests = sum(ccd_data.values())
percentages = {k: (v/total_requests)*100 for k,v in ccd_data.items()}

# Convert your ccd_data to DataFrame with proper column names
ccd_df = pd.DataFrame.from_dict(ccd_data, orient='index', columns=['Waste_Count'])
ccd_df.index.name = 'NAME'
ccd_df.reset_index(inplace=True)

# Merge with shapefile
gdf = gdf.merge(ccd_df, on='NAME', how='left')

# Calculate percentages for each district
gdf['Percentage'] = gdf['Waste_Count'] / total_requests * 100

# Convert to Web Mercator for basemap
gdf_web = gdf.to_crs(epsg=3857)

# Create visualization
fig, ax = plt.subplots(figsize=(14, 12))

# Plot the data using the correct column name ('Waste_Count')
if not gdf_web.empty:
    gdf_web.plot(column='Waste_Count', 
                cmap='YlOrRd', 
                edgecolor='black', 
                linewidth=0.8, 
                legend=True, 
                ax=ax,
                legend_kwds={
                    'label': "Number of Human Waste Complaints",
                    'orientation': "vertical"
                })
    
    # Add labels
    for idx, row in gdf_web.iterrows():
        centroid = row['geometry'].centroid
        label_text = (f"District {row['NAME']}\n"
                     f"{row['Waste_Count']:,} incidents\n"
                     f"{row['Percentage']:.1f}%")
        
        ax.text(centroid.x, centroid.y, label_text,
               ha='center', va='center', fontsize=9,
               bbox=dict(facecolor='white', alpha=0.8, boxstyle='round', pad=0.3))
else:
    print("Warning: GeoDataFrame is empty after merge")

# Add basemap
try:
    ctx.add_basemap(ax, source=ctx.providers.OpenStreetMap.Mapnik, zoom=12)
except Exception as e:
    print(f"Couldn't load basemap: {e}")

# Customize
ax.set_axis_off()
plt.title(f'Oakland 311 Human Waste Complaints by Council District\nTotal: {total_requests:,} incidents', 
         fontsize=12)

# Add percentage legend
handles = [Patch(facecolor='none', edgecolor='none',
               label=f"District {dist}: {percentages[dist]:.1f}%") for dist in ccd_data]
ax.legend(handles=handles, 
          title='Percentage Distribution', 
          loc='center left', 
          bbox_to_anchor=(0.8, 0.2))

# Adjust layout
plt.tight_layout()  # Leave space for legend

# Save and show
plt.show()