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

# Собираем сегменты и добавляем LineCollection для каждой группы толщин
for lw_group, subset in edges_gdf.groupby(np.round(edges_gdf["lw"], 3)):
    if subset.empty:
        continue
    # Получаем список координатных массивов (каждая geometry может быть LineString или MultiLineString)
    segments = []
    for geom in subset.geometry:
        if geom is None:
            continue
        # MultiLineString -> итерируемся по частям
        try:
            geoms = geom.geoms
        except Exception:
            geoms = [geom]
        for part in geoms:
            coords = np.asarray(part.coords)
            if len(coords) >= 2:
                segments.append(coords)

    if not segments:
        continue

    # подложка (мягкое свечение)
    lc_back = LineCollection(segments,
                             linewidths=lw_group * 3,
                             colors=yellow,
                             alpha=0.06,
                             linestyles='solid',
                             capstyle='round',
                             joinstyle='round')
    ax.add_collection(lc_back)

    # основная линия
    lc_main = LineCollection(segments,
                             linewidths=lw_group * 1.0,
                             colors=yellow,
                             alpha=1.0,
                             linestyles='solid',
                             capstyle='round',
                             joinstyle='round')
    ax.add_collection(lc_main)

ax.autoscale()
ax.set_axis_off()
plt.tight_layout(pad=0)
plt.savefig("tashkent_yellow_roads_minimal_linecollection.png", dpi=300, facecolor=fig.get_facecolor(),
            bbox_inches="tight", pad_inches=0)
plt.show()