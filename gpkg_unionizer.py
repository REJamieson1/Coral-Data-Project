import geopandas as gpd

lats = []
lons = []
regions = {}

for region in regions:
    gdf = gpd.read_file(f'/{region}/Benthic-Map/benthic.gpkg')
    merge_feature = gdf.geometry.union_all()
    gdf2 = gpd.GeoDataFrame(geometry=[merge_feature], crs="EPSG:4326")
    gdf2.to_file(f'/{region}_union.gpkg', driver="GPKG")
