# 🛰️ Jobar Satellite Intelligence Suite: Advanced Geospatial Damage Assessment

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Earth Engine](https://img.shields.io/badge/Google-Earth%20Engine-green.svg)](https://earthengine.google.com/)

## 🌟 Vision
The **Jobar Satellite Intelligence Suite** is a cutting-edge analytical framework designed to bridge the gap between orbital raw data and actionable urban insights. Specifically tailored for the Jobar area in Damascus, this tool leverages multi-spectral satellite imagery and advanced computer vision to provide rapid, accurate, and objective assessments of structural integrity and urban evolution.

---

## 💼 Executive Summary (Business & Strategy)

### The Problem
Traditional urban damage assessment in conflict or disaster zones is often slow, dangerous, and subjective. Decision-makers lack the real-time data necessary to prioritize humanitarian aid, plan reconstruction, or monitor urban recovery effectively.

### Our Solution
This suite automates the entire lifecycle of satellite intelligence:
1.  **Automated Data Acquisition:** Bypasses manual sourcing by directly interfacing with the Copernicus Sentinel-2 constellation.
2.  **Rapid Assessment:** Replaces weeks of manual survey with minutes of algorithmic analysis.
3.  **Objective Reporting:** Provides quantifiable metrics (damage ratios, structure counts) that are free from human bias.

### Key Use Cases
*   **Humanitarian Relief:** Identify high-priority areas for emergency response.
*   **Urban Planning & Recovery:** Monitor the progress of reconstruction over time.
*   **NGO & International Monitoring:** Provide verifiable data for structural change reports.
*   **Real Estate & Insurance:** Assess large-scale property impact after significant events.

---

## 🛠️ Technical Deep Dive (Engineering & Data Science)

### System Architecture
The suite is built on a modular Python architecture consisting of two primary engines:

#### 1. Imagery Acquisition Engine (`JobarSatelliteDownloader`)
*   **Source:** Copernicus Sentinel-2 Surface Reflectance (`COPERNICUS/S2_SR`).
*   **Precision:** Targeted at Jobar, Damascus (`[36.3411, 33.5317]`).
*   **Logic:** Implements a cloud-optimized selection algorithm (filters by `CLOUD_COVERAGE_ASSESSMENT` and date range) to ensure maximum image clarity.
*   **Export:** Generates high-resolution GeoTIFF files ready for spatial analysis.

#### 2. Computer Vision Engine (`JobarSatelliteAnalysis`)
*   **Input Handling:** Uses `rasterio` for robust handling of geospatial raster data.
*   **Processing Pipeline:**
    *   **Normalization:** Grayscale conversion for structural isolation.
    *   **Feature Extraction:** Employs **Canny Edge Detection** (dual-threshold) to map building footprints and infrastructure boundaries.
    *   **Structural Quantification:** Contour detection via `cv2.findContours` to enumerate identified structures.
    *   **Damage Profiling:** Binary thresholding and pixel-ratio analysis to estimate the "Damage Intensity Map."

### Tech Stack
| Category | Libraries |
| :--- | :--- |
| **Geospatial** | `ee`, `geemap`, `rasterio`, `geopandas`, `folium` |
| **Computer Vision** | `OpenCV (cv2)`, `Pillow`, `scikit-learn` |
| **Data & Viz** | `numpy`, `matplotlib`, `earthpy` |

---

## 🚀 Getting Started

### Prerequisites
1.  **Python 3.8+**
2.  **Google Earth Engine Account:** You must have an active GEE account. [Sign up here](https://earthengine.google.com/).
3.  **GEE Authentication:** Ensure your environment is authenticated:
    ```bash
    earthengine authenticate
    ```

### Installation
Clone the repository and install dependencies:
```bash
git clone https://github.com/your-repo/jobar-satellite-analysis.git
cd jobar-satellite-analysis
pip install -r requirements.txt
```

---

## 📖 Usage Guide

### Running the Full Suite
The main entry point automates the download, analysis, and visualization:
```bash
python satellite_analysis.py
```

### Understanding the Output
1.  **`jobar_satellite.tif`:** The high-resolution source image retrieved from Sentinel-2.
2.  **Analysis Report (Console):**
    *   `total_structures`: Number of distinct buildings/structures detected.
    *   `damage_areas`: A ratio (0.0 to 1.0) indicating the intensity of detected structural anomalies.
3.  **Visual Dashboard:** A 3-panel visualization showing:
    *   **Panel 1:** Original Satellite Imagery (True Color).
    *   **Panel 2:** Edge-Detected Infrastructure Map.
    *   **Panel 3:** Heatmap of Potential Damage Zones.

---

## 🧪 Methodology: Under the Hood

### Canny Edge Detection
The system uses the Canny algorithm to find the "skeleton" of the city. By identifying areas where color intensity changes sharply, it maps out the boundaries of buildings. Discontinuities in these edges often correlate with structural damage or debris.

### Damage Intensity Calculation
The system applies a binary threshold to the processed imagery. Darker pixels in specific spectral bands often represent shadows, rubble, or destroyed roofs. By calculating the ratio of these pixels within detected structure boundaries, the tool derives a quantifiable "Damage Ratio."

---

## 🗺️ Roadmap
- [ ] **Temporal Change Detection:** Automatically compare imagery across two dates to show "Before vs. After" damage.
- [ ] **AI-Powered Classification:** Integrate a Convolutional Neural Network (CNN) to classify damage into "Minor," "Major," and "Total Destruction."
- [ ] **Web Dashboard:** A Streamlit-based interactive UI for non-technical users.
- [ ] **Multi-City Support:** Generalize the downloader for any global coordinates.

---

## ⚖️ License
Distributed under the MIT License. See `LICENSE` for more information.

## 🤝 Contributing
Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

---
**Zero to Hero:** *Empowering urban recovery through orbital intelligence.*
