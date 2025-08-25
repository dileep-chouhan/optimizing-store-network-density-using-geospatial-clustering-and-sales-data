import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import geopandas as gpd
from shapely.geometry import Point
# --- 1. Synthetic Data Generation ---
# Generate synthetic data for store locations, sales, and customer density
np.random.seed(42)  # for reproducibility
num_stores = 50
store_data = {
    'StoreID': range(1, num_stores + 1),
    'Longitude': np.random.uniform(-122.5, -122, num_stores),
    'Latitude': np.random.uniform(37.7, 37.8, num_stores),
    'Sales': np.random.randint(10000, 100000, num_stores),
    'CustomerDensity': np.random.randint(100, 1000, num_stores)
}
df_stores = pd.DataFrame(store_data)
# Create geometry column for geospatial analysis
df_stores['geometry'] = df_stores.apply(lambda row: Point(row['Longitude'], row['Latitude']), axis=1)
gdf_stores = gpd.GeoDataFrame(df_stores, geometry='geometry', crs="EPSG:4326")
# --- 2. Geospatial Clustering and Analysis ---
# (Simplified clustering for demonstration;  DBSCAN or other methods could be used for more robust clustering)
# This example uses a simple distance-based approach for demonstration.  Real-world applications would benefit from more sophisticated methods.
# Calculate distance between stores (simplified;  consider using a more efficient spatial index for large datasets)
distances = gdf_stores.geometry.distance(gdf_stores.geometry.iloc[0]) #distance from first store
#Identify clusters based on a simple threshold (adjust as needed)
distance_threshold = 0.02 # Adjust this threshold based on your needs and the unit of your coordinates
gdf_stores['Cluster'] = (distances <= distance_threshold).astype(int)
# --- 3. Sales Performance Analysis within Clusters ---
cluster_sales = gdf_stores.groupby('Cluster')['Sales'].agg(['mean', 'sum', 'count'])
print("Sales Performance by Cluster:\n", cluster_sales)
# --- 4. Visualization ---
#Plot store locations and clusters
fig, ax = plt.subplots(1, 1, figsize=(10, 6))
gdf_stores.plot(column='Cluster', ax=ax, legend=True, markersize=50, cmap='viridis')
plt.title('Store Locations and Clusters')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
output_filename = 'store_locations.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
#Plot sales vs customer density
plt.figure(figsize=(10, 6))
plt.scatter(gdf_stores['CustomerDensity'], gdf_stores['Sales'], c=gdf_stores['Cluster'], cmap='viridis')
plt.title('Sales vs. Customer Density')
plt.xlabel('Customer Density')
plt.ylabel('Sales')
plt.colorbar(label='Cluster')
output_filename2 = 'sales_vs_density.png'
plt.savefig(output_filename2)
print(f"Plot saved to {output_filename2}")
#Further analysis (not shown here, but would typically involve):
# - More sophisticated clustering algorithms (DBSCAN, K-Means) to identify optimal cluster sizes and shapes.
# - Regression analysis to model the relationship between sales, customer density, and location.
# - Spatial interpolation to estimate customer density in areas without stores.
# - Consideration of additional factors (e.g., demographics, competition).