"""
Satellite Image Analysis for Jobar Area
This script processes and analyzes satellite imagery of Jobar, Damascus
"""

import rasterio
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import cv2
from sklearn.cluster import KMeans
import geopandas as gpd
import earthpy as et
import earthpy.spatial as es
import earthpy.plot as ep
import ee
import geemap
import folium
from datetime import datetime

class JobarSatelliteAnalysis:
    def __init__(self):
        self.image_path = None
        self.image_data = None
        
    def load_image(self, image_path):
        """Load satellite image"""
        try:
            self.image_path = image_path
            with rasterio.open(image_path) as src:
                self.image_data = src.read()
            return True
        except Exception as e:
            print(f"Error loading image: {e}")
            return False
    
    def analyze_damage(self):
        """Analyze structural damage using image processing"""
        if self.image_data is None:
            return None
            
        # Convert to grayscale for structural analysis
        gray = cv2.cvtColor(self.image_data, cv2.COLOR_BGR2GRAY)
        
        # Apply edge detection
        edges = cv2.Canny(gray, 100, 200)
        
        # Use contour detection to identify structures
        contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        return {
            'total_structures': len(contours),
            'damage_areas': self._identify_damage_areas(gray)
        }
    
    def _identify_damage_areas(self, gray_image):
        """Identify potentially damaged areas using image segmentation"""
        # Apply threshold to identify dark areas (potential damage)
        _, thresh = cv2.threshold(gray_image, 127, 255, cv2.THRESH_BINARY)
        
        # Calculate percentage of damaged areas
        damage_ratio = np.sum(thresh == 0) / thresh.size
        return damage_ratio
    
    def generate_report(self):
        """Generate analysis report"""
        if self.image_data is None:
            return "No image data loaded"
            
        damage_analysis = self.analyze_damage()
        
        report = {
            'image_size': self.image_data.shape,
            'analysis_results': damage_analysis,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        return report
    
    def visualize_analysis(self):
        """Visualize the analysis results"""
        if self.image_data is None:
            return
            
        plt.figure(figsize=(15, 5))
        
        # Original image
        plt.subplot(131)
        plt.imshow(self.image_data)
        plt.title('Original Satellite Image')
        
        # Edge detection
        plt.subplot(132)
        edges = cv2.Canny(self.image_data, 100, 200)
        plt.imshow(edges, cmap='gray')
        plt.title('Structure Detection')
        
        # Damage analysis
        plt.subplot(133)
        damage_map = self._identify_damage_areas(cv2.cvtColor(self.image_data, cv2.COLOR_BGR2GRAY))
        plt.imshow(damage_map, cmap='hot')
        plt.title('Damage Analysis')
        
        plt.tight_layout()
        plt.show()

class JobarSatelliteDownloader:
    def __init__(self):
        # Initialize Earth Engine
        ee.Initialize()
        
    def download_jobar_imagery(self, start_date='2024-01-01', end_date='2024-12-31'):
        """Download satellite imagery for Jobar area"""
        # Jobar, Damascus coordinates (approximate)
        jobar_coords = ee.Geometry.Point([36.3411, 33.5317])
        
        # Get Sentinel-2 imagery
        sentinel_collection = (ee.ImageCollection('COPERNICUS/S2_SR')
            .filterBounds(jobar_coords)
            .filterDate(start_date, end_date)
            .sort('CLOUD_COVERAGE_ASSESSMENT'))
        
        # Get the least cloudy image
        image = sentinel_collection.first()
        
        # Create a map centered on Jobar
        map_jobar = geemap.Map(center=[33.5317, 36.3411], zoom=14)
        map_jobar.add_layer(image, {'bands': ['B4', 'B3', 'B2'], 'min': 0, 'max': 3000}, 'Jobar')
        
        # Save the image
        output_path = 'jobar_satellite.tif'
        geemap.ee_export_image(image, filename=output_path, scale=10)
        
        return output_path

def main():
    # First download the satellite image
    downloader = JobarSatelliteDownloader()
    try:
        image_path = downloader.download_jobar_imagery()
        print(f"Successfully downloaded satellite image to {image_path}")
        
        # Then analyze it
        analyzer = JobarSatelliteAnalysis()
        if analyzer.load_image(image_path):
            print("Image loaded successfully")
            report = analyzer.generate_report()
            print("Analysis Report:", report)
            analyzer.visualize_analysis()
        else:
            print("Failed to load image")
    except Exception as e:
        print(f"Error downloading satellite image: {e}")

if __name__ == "__main__":
    main()
