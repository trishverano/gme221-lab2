# GmE 221 – Laboratory Exercise 2 
## Overview 
This laboratory performs a parcel–landuse overlay analysis using Python 
(GeoPandas). 
Spatial data are retrieved from PostGIS using minimal SQL.   
Overlay, area computation, percentage calculation, and classification are 
executed in Python. 
The final output is exported as a GeoJSON file for visualization in QGIS. --- 
## Environment Setup - Python 3.x - PostgreSQL with PostGIS - GeoPandas, SQLAlchemy, psycopg2 --- 
## How to Run 
1. Activate the virtual environment 
2. Run `analysis.py` to execute the overlay and classification 
3. Load the generated GeoJSON file in QGIS --- 
## Outputs 
- GeoJSON file: `output/dominant_residential.geojson` 
- Visualization in QGIS 
## Reflection 1
In PostGIS, geometry is stored as a spatial data type inside a database. It exists as structured data that can be indexed and queried using SQL. When the same geometry is loaded into GeoPandas, it is converted into Shapely objects inside a GeoDataFrame. This means PostGIS focuses on storage and management, while GeoPandas focuses on representation and manipulation in Python.

This step is considered Input (IO) because we only transferred data from one format to another. No intersection, area calculation, or classification was performed. According to Lecture 3, algorithms follow an Input–Process–Output structure. In this stage, we only handled the Input — preparing geometry and attributes so they can be used later in the Process stage.

The geometry and attribute components remained the same, but their representation changed from database format to Python objects. The analysis has not started yet — we only prepared the data for computation.

## Reflection 2
In this part, I moved from simply loading data to actually processing it. First, I reprojected the layers to a projected CRS so that area calculations would be accurate in meters. Using a geographic CRS like EPSG:4326 would measure area in degrees, which would not be meaningful for size comparison. This shows that CRS choice directly affects the accuracy of spatial measurements.

The overlay operation created new spatial units that did not previously exist. Each intersection between a parcel and a landuse polygon produced a new geometry representing a fragment of the original parcel. This means overlay does not just combine layers — it generates new spatial features based on geometric relationships.

The classification step is part of the analysis process because it applies a decision rule to the computed values. By using a threshold (percentage ≥ 60), I translated measurement into a spatial decision. This classification can be sensitive to sliver geometries or topology errors, since very small fragments could slightly change percentage values. Changing the dominance threshold would also affect the spatial pattern, because more or fewer parcels would meet the condition.
