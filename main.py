import osmnx as ox
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

G = ox.graph_from_place("Tashkent, Uzbekistan", network_type="drive", simplify=True)
_, edges_gdf = ox.graph_to_gdfs(G)