import geopandas as gpd
import random

number_of_points = 20
lats = []
lons = []
regions = {
    "Andaman-Sea-20230309235804": 2479,
    "Bermuda-20230328225056": 86,
    "Brazil-20230310004005": 129,
    "Central-Indian-Ocean-20230310001123": 958,
    "Central-South-Pacific-20230310003051": 529,
    "Coral-Sea-20230310000950": 211,
    "Eastern-Africa---Madagascar-20230309235254": 3206,
    "Eastern-Micronesia-20230310003732": 1460,
    "Eastern-Papua-New-Guinea---Solomon-Islands-20230310000210": 3722,
    "Eastern-Tropical-Pacific-20230310004005": 207,
    "Great-Barrier-Reef-and-Torres-Strait-20230310013521": 2104,
    "Hawaiian-Islands-20230309235255": 319,
    "Mesoamerica-20230310002848": 1673,
    "Northern-Caribbean--Florida---Bahamas-20230310014129": 4558,
    "Northwestern-Arabian-Sea-20230310014334": 911,
    "Philippines-20230310023925": 6320,
    "Red-Sea---Gulf-of-Aden-20230310014131": 3033,
    "South-China-Sea-20230310001832": 310,
    "Southeast-Asian-Archipelago-20230310000615": 9081,
    "Southeastern-Asia-20230310013653": 1508,
    "Southeastern-Caribbean-20230310014130": 1371,
    "Southern-Asia-20230310000614": 295,
    "Subtropical-Eastern-Australia-20230310004411": 32,
    "Timor---Arafura-Seas-20230310000037": 1783,
    "Western-Africa-20230310004410": 976,
    "Western-Australia-20230310001457": 1193,
    "Western-Indian-Ocean-20230309235254": 525,
    "Western-Micronesia-20230310012947": 416
}

for i in range(number_of_points):
    region = random.choices(list(regions), weights=regions.values(), k=1)[0]
    gdf = gpd.read_file(f'/Users/rejamieson/Desktop/Desktop - RE’s MacBook Pro/CompBio/All ACA/unions/{region}_union.gpkg')
    # Random feature
    point = gdf.sample_points(size=1).geometry.iloc[0]
    lon = round(point.x, 4)
    lat = round(point.y, 4)
    lons.append(lon)
    lats.append(lat)

print(lons, lats)