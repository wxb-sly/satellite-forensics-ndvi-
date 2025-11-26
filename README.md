# Satellite Forensics: Catchment Land Use Change Detection

### 🚨 Mission Objective
To detect and quantify deforestation within a catchment area using multispectral satellite imagery, providing the "Forensic Evidence" for increased flood risk.

### 🛰️ The Evidence
![NDVI Change Detection](data/reports/figures/destr_evi.png)

### 🛠️ Tech Stack
*   **Engine:** Python 3.11 (Conda Environment)
*   **Geospatial Core:** Rasterio (Input/Output), NumPy (Array Math)
*   **Visualization:** Matplotlib (Custom Colormaps)

### ⚙️ Engineering Logic
1.  **Simulation:** Generated synthetic multispectral Landsat/Sentinel-2 data (Red & Near-Infrared bands) to simulate a 10-year urbanization scenario.
2.  **Physics (Spectral Analysis):**
    *   Vegetation reflects NIR (Chlorophyll) and absorbs Red.
    *   Concrete/Soil reflects both differently.
3.  **Algorithm (NDVI):**
    *   Calculated **Normalized Difference Vegetation Index**:
    *   $$NDVI = \frac{(NIR - Red)}{(NIR + Red)}$$
4.  **Change Detection:** Applied thresholding ($NDVI < 0.4$) to classify "Urban" vs. "Forest" pixels and calculated the percentage delta over time.

### 🚀 How to Run
1.  Clone the repository.
2.  **CRITICAL:** Use Conda for geospatial dependencies.
    ```bash
    conda create -n M3_geospatial python=3.11
    conda activate M3_geospatial
    conda install -c conda-forge rasterio matplotlib numpy
    ```
3.  Execute the pipeline:
    ```bash
    python src/main.py
    ```

### 📊 Results
*   **Scenario:** 10-Year Urban Expansion Event.
*   **Forest Loss:** **25.0%**
*   **Implication:** Reduction in catchment roughness and infiltration, leading to higher peak flood discharges.

### 📂 Data Provenance
*   **Source:** Synthetic Generator (Gaussian/Random Normal Distribution).
*   **Resolution:** 100x100 Grid (Simulating 30m Landsat pixel resolution).
*   **Bands Modeled:** Red (Band 4), Near-Infrared (Band 5).
