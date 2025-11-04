import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import Voronoi, voronoi_plot_2d, Delaunay

#data
data = pd.read_csv("gaiaDataNearSun.csv")
subset = data.sample(n=200, random_state=42)
points_2d = subset[['l', 'b']].values

#Voronoi and Delaunay
vor = Voronoi(points_2d)
tri = Delaunay(points_2d)

#plotting only voronoi
fig1, ax1 = plt.subplots(figsize=(10, 8))
ax1.set_facecolor('black')
fig1.patch.set_facecolor('black')


voronoi_plot_2d(vor, ax=ax1, show_vertices=False, line_colors='cyan', line_width=1, line_alpha=0.7, point_size=5)

#plotting stars
ax1.plot(points_2d[:, 0], points_2d[:, 1],
         'o', color='#FF00FF', markersize=3, markeredgecolor='white', alpha=0.8)

#plot1
ax1.set_title("Voronoi Diagram of Nearby Stars (Cosmic Voids)", color='white')
ax1.set_xlabel("Galactic Longitude l (deg)", color='white')
ax1.set_ylabel("Galactic Latitude b (deg)", color='white')
ax1.set_xticks([])
ax1.set_yticks([])
ax1.spines['left'].set_color('white')
ax1.spines['bottom'].set_color('white')
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.tick_params(axis='x', colors='white')
ax1.tick_params(axis='y', colors='white')

plt.tight_layout(pad=3.0)



#cosmic web (Delaunay and Voronoi combined)
fig2, ax2 = plt.subplots(figsize=(10, 8))
ax2.set_facecolor('black')
fig2.patch.set_facecolor('black')

#fill voronoi regions (voids) for diferentiation
for region in vor.regions:
    if not -1 in region and region:
        polygon = [vor.vertices[i] for i in region]
        ax2.fill(*zip(*polygon), color='#0A0A2A', alpha=0.5, linewidth=0)

#draw edges (void boundaries)
for ridge in vor.ridge_vertices:
    ridge = np.asarray(ridge)
    if np.all(ridge >= 0):
        ax2.plot(vor.vertices[ridge, 0], vor.vertices[ridge, 1], 'cyan', alpha=0.3, linewidth=0.8)

#Delaunay edges (fliments)
ax2.triplot(points_2d[:, 0], points_2d[:, 1], tri.simplices.copy(),
            color='#FFB830', # Bright Gold/Yellow for filaments
            linewidth=0.8,
            alpha=0.7)

#stars
ax2.plot(points_2d[:, 0], points_2d[:, 1],
         'o', color='#FF00FF', markersize=3, markeredgecolor='white', alpha=0.8)

#plot 2
ax2.set_title("Simulated Cosmic Web: Voids (Fill) & Filaments (Lines)", color='white')
ax2.set_xlabel("Galactic Longitude l (deg)", color='white')
ax2.set_ylabel("Galactic Latitude b (deg)", color='white')
ax2.set_xticks([])
ax2.set_yticks([])
ax2.spines['left'].set_color('white')
ax2.spines['bottom'].set_color('white')
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.tick_params(axis='x', colors='white')
ax2.tick_params(axis='y', colors='white')
l_min, l_max = points_2d[:, 0].min() - 5, points_2d[:, 0].max() + 5
b_min, b_max = points_2d[:, 1].min() - 5, points_2d[:, 1].max() + 5

ax2.set_xlim(l_min, l_max)
ax2.set_ylim(b_min, b_max)

plt.show()