# Cosmic Web Simulation: Voronoi and Delaunay Structures in Stellar Data

## 📘 Project Overview
This project visualizes the **large-scale structure of the universe**—specifically **cosmic voids** and **filaments**—using **Voronoi diagrams** and **Delaunay triangulations** on real stellar data.  

By modeling the distribution of nearby stars (from the *Gaia dataset*), the code simulates the **spatial geometry of the cosmic web**, where:
- **Voronoi cells** represent *cosmic voids* — regions of sparse matter.
- **Delaunay edges** represent *filaments* — bridges connecting galaxies and clusters.

---

## 🧠 Model & Approach
- **Data**: The input file `gaiaDataNearSun.csv` contains galactic coordinates `l` (longitude) and `b` (latitude) for stars near the Sun.
- **Voronoi Diagram**: Used to approximate regions of gravitational emptiness (voids).
- **Delaunay Triangulation**: Represents gravitational connections between stars (filaments).
- **Visualization**: Two high-contrast plots (dark theme) show the structures separately and combined.

---

## 🧪 Experiment
1. Randomly sampled **200 stars** from the dataset for clarity.
2. Computed:
   - Voronoi tessellation of the galactic coordinates.
   - Delaunay triangulation on the same data points.
3. Generated two visualizations:
   - **Plot 1:** Voronoi diagram alone (highlighting void boundaries).
   - **Plot 2:** Combined visualization (voids + filaments) to represent the cosmic web.

---

## 📊 Results
- The **Voronoi-only plot** reveals star clustering and sparse zones, suggesting spatial asymmetry.
- The **combined plot** models cosmic structure analogously to how galaxies form networks in 3D space.
- Demonstrates how spatial geometry techniques can uncover physical relationships in astronomical data.

---

## 🧩 File Structure
├── gaiaDataNearSun.csv # Input dataset (galactic coordinates)
├── cosmic_web_simulation.py # Main Python script
├── paper.pdf # 2-page LaTeX explanation (Model, Approach, Experiment, Conclusions)
└── README.md # Project documentation


---

## ⚙️ Requirements
Install dependencies with:
```bash
pip install numpy pandas matplotlib scipy
```
---
##🚀 Running the Code
1. Place your dataset (gaiaDataNearSun.csv) in the same directory.
2. Run the Python script:
```bash
python cosmic_web_simulation.py
```
3. Two figures will be displayed:
   - Voronoi Diagram of Nearby Stars
   - Simulated Cosmic Web (Voronoi + Delaunay)
---

## 📖 Conclusions
- The combination of Voronoi and Delaunay analysis provides a powerful geometric model for visualizing complex spatial phenomena.
- Even using 2D projections, this model effectively captures voids and filamentary networks similar to those found in cosmological simulations.
- The experiment highlights how computational geometry can bridge astronomy and data science.
