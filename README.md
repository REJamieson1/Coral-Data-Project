# Coral-Data-Project
# Description
  The goal of this project is to create a data set of random coordinates of reefs around the world and give them a simple reef classification type. The reefs are observed at two scales with satellite images with the Allen Coral Atlas coral/algae extent benthic data map. The first scale is a 10km by 10km square and the second is 180km by 180km. Once reef classification is complete, reef isolation and shape metrics are the next tasks to tackle.

# Sample_Web-sender.R
  Takes coordinates, logs them on a google sheet, and opens ACA at the coordinates at both scales. The function for calculating frame size or zoom scale is f(x) = 42300e^{-.7x}, where x is the ACA website zoom scale and f(x) is the actual scale size in km.

# Reef Data - Sample 1.csv
  Link Row
  
    - Link to point in ACA at first scale
  
  Latitude & Longitude
  
  Reef Classification 1 & 2
  
    - Having Reef Classification 2 default to Reef Classification 1 makes data collection quicker.
  
  Notes

# Shape Metrics (from Fragstats.org)
  (P1) Area
  
  (P2) Perimeter
  
  (P3) Radius of Gyration
  
  (P1) Perimeter-Area Ratio
  
  (P2) Shape Index
  
  (P3) Fractal Dimension Index
  
  (P4) Related Circumscribing Circle
  
  (P5) Contiguity Index
  
  (P1) Core Area
  
  (P2) Number of Core Areas
  
  (P3) Core Area Index
  
  (P1) Edge Contrast Index
  
  (P1) Euclidean Nearest-Neighbor Distance
  
  (P2) Proximity Index
  
  (P3) Similarity Index

# Data Classification Key
  Fringing (F)
    
    Reefs are classified as fringing if it looks like a boat could not drive in between land and the coral/algae extent. This means the coral/algae is often less than 1.5 km away from land.
  
  Barrier (B)
    
    Barrier reefs are classified in the opposite way of fringing. The reef is a barrier if it looks like a boat could drive in between land and the coral/algae extent. This means the coral/algae is often greater than 1.5 km away from land. For large barriers far from land a somewhat continuous structure must exist.
  
  Atoll (A)
    
    An atoll reef is classified as having a somewhat continuous coral/algae perimeter often with land. Small patches of coral/algae or land may exist within the atoll.
  
  Patch (P)
    
    Patches are the miscellaneous group of unidentifiable reefs. If a reef is unidentifiable at a specific scale, it is labeled as a patch. If a reef’s second scale is a patch, then the reef cannot be classified.
  
  No Reef (NR)
    
    The coordinates are labeled as no reef if there are no visible patches at the first scale.
  
  Missing Data (MD)
    
    The coordinates are labeled as missing data if there are clearly missing chunks in the coral/algae extent or if the shape is obviously an error. These often show up as having long straight edges orthogonal to the axis.
  
  Multiple Classification (Comma separated)
    
    A reef has multiple comma separated classifications if it contains a significant identifiable amount of each classification.
