import geopandas as gpd 
from sqlalchemy import create_engine 
# Database connection parameters 
host = "localhost" 
port = "5434" 
dbname = "gme221" 
user = "postgres" 
password = "XYZ420subsist" 
# Create connection string 
conn_str = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{dbname}" 
# Create SQLAlchemy engine 
engine = create_engine(conn_str)
# Minimal SQL queries (no spatial operations) 
sql_parcel = "SELECT parcel_pin, geom FROM public.parcel" 
sql_landuse = "SELECT name, geom FROM public.landuse" 
# Load data into GeoDataFrames 
parcels = gpd.read_postgis(sql_parcel, engine, geom_col="geom") 
landuse = gpd.read_postgis(sql_landuse, engine, geom_col="geom") 
print(parcels.head()) 
print(landuse.head()) 
# print(parcels.head()) 
# print(landuse.head()) 
print(parcels.crs) 
print(landuse.crs) 
print(parcels.geometry.type.unique()) 
print(landuse.geometry.type.unique()) 
# Reproject to EPSG:3395 for area calculations 
parcels = parcels.to_crs(epsg=3395) 
landuse = landuse.to_crs(epsg=3395) 
# verify and visualize each step in your analysis.py
print(parcels.head())
# This will display the geometry of parcels in WKT format. 
print(parcels.geometry) 
#  compute parcel area  - This creates a new attribute: total_area (in square meters)
parcels["total_area"] = parcels.geometry.area
print(parcels["total_area"]) 
#Display the table again in your terminal
print(parcels.head()) # You are now transforming geometry into measurable quantities. This is a geometric algorithm 
#operating on polygon primitives. 
# Overlay computes spatial intersection between parcel and landuse polygons.
overlay = gpd.overlay(parcels, landuse, how="intersection") 
overlay["landuse_area"] = overlay.geometry.area 
print(overlay.head()) ## result each row represent a spatial relationship
# Compute percentage ; You will convert  - Geometry → Area → Ratio → Percentage # This is measurement transformed into interpretable information.
overlay["percentage"] = ( 
overlay["landuse_area"] / overlay["total_area"] 
) * 100 
overlay["percentage"] = overlay["percentage"].round(2) 
print(overlay.head())

# This implements: Attribute selection (name == "Residential"), Threshold filtering (percentage >= 60), Boolean logic and Spatial classification 
# At this point, each remaining feature represents: A parcel where Residential landuse occupies at least 60% of its area. 
#This is no longer just geometry processing. It is spatial reasoning expressed computationally. 
dominant_res = overlay[ 
((overlay["name"] == "Residential Zone - Low Density") | 
(overlay["name"] == "Residential Zone - Medium Density")) & 
(overlay["percentage"] >= 60) 
].copy() 
print(dominant_res.head()) 
