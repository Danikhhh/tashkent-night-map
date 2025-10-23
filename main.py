import osmnx as ox
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

G = ox.graph_from_place("Tashkent, Uzbekistan", network_type="drive", simplify=True)
_, edges_gdf = ox.graph_to_gdfs(G)

def get_primary_highway_type(hwy):
    if isinstance(hwy, list):
        return hwy[0]
    return hwy

width_map = {
    "motorway": 0.9,
    "trunk": 0.8,
    "primary": 0.7,
    "secondary": 0.55,
    "tertiary": 0.45,
    "residential": 0.3,
    "service": 0.25,
}

def compute_linewidth(row):
    h = row.get("highway", None)
    if h is None:
        return 0.25
    ht = get_primary_highway_type(h)
    return width_map.get(ht, 0.25)

edges_gdf["lw"] = edges_gdf.apply(compute_linewidth, axis=1)

fig, ax = plt.subplots(figsize=(12, 12), facecolor="black")
ax.set_facecolor("black")
yellow = "#FFEA00"