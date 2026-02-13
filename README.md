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
## Reflection
In PostGIS, geometry is stored as a spatial data type inside a database. It exists as structured data that can be indexed and queried using SQL. When the same geometry is loaded into GeoPandas, it is converted into Shapely objects inside a GeoDataFrame. This means PostGIS focuses on storage and management, while GeoPandas focuses on representation and manipulation in Python.

This step is considered Input (IO) because we only transferred data from one format to another. No intersection, area calculation, or classification was performed. According to Lecture 3, algorithms follow an Input–Process–Output structure. In this stage, we only handled the Input — preparing geometry and attributes so they can be used later in the Process stage.

The geometry and attribute components remained the same, but their representation changed from database format to Python objects. The analysis has not started yet — we only prepared the data for computation.
