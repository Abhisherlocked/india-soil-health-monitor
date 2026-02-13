"""
Mock data provider for development and demo
Generates realistic India soil health data
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random

class MockDataProvider:
    """Generates realistic mock satellite data for India"""
    
    def __init__(self):
        self.name = "Mock Data Provider"
        
    def get_ndvi_data(self, region, start_date, end_date):
        """
        Generate mock NDVI (vegetation health) data
        
        Returns realistic values:
        - Forests: 0.6-0.8 (high)
        - Agriculture: 0.4-0.6 (moderate)
        - Degraded: 0.1-0.3 (low)
        """
        # Simulate seasonal variation
        dates = pd.date_range(start=start_date, end=end_date, freq='W')
        
        # Base NDVI with seasonal pattern
        base_ndvi = 0.55
        seasonal_variation = [
            base_ndvi + 0.15 * np.sin(2 * np.pi * i / 52) 
            for i in range(len(dates))
        ]
        
        # Add random noise
        ndvi_values = [
            max(0.1, min(0.9, val + np.random.normal(0, 0.05))) 
            for val in seasonal_variation
        ]
        
        return {
            'dates': dates.tolist(),
            'ndvi': ndvi_values,
            'mean': np.mean(ndvi_values),
            'std': np.std(ndvi_values),
            'min': np.min(ndvi_values),
            'max': np.max(ndvi_values)
        }
    
    def get_evi_data(self, region, start_date, end_date):
        """Generate mock EVI (Enhanced Vegetation Index) data"""
        ndvi_data = self.get_ndvi_data(region, start_date, end_date)
        
        # EVI is typically slightly lower than NDVI
        evi_values = [val * 0.85 for val in ndvi_data['ndvi']]
        
        return {
            'dates': ndvi_data['dates'],
            'evi': evi_values,
            'mean': np.mean(evi_values),
            'std': np.std(evi_values),
            'min': np.min(evi_values),
            'max': np.max(evi_values)
        }
    
    def get_ndmi_data(self, region, start_date, end_date):
        """Generate mock NDMI (moisture) data"""
        ndvi_data = self.get_ndvi_data(region, start_date, end_date)
        
        # Moisture correlates with vegetation but with more variation
        ndmi_values = [
            max(0.0, min(0.6, val * 0.7 + np.random.normal(0, 0.08)))
            for val in ndvi_data['ndvi']
        ]
        
        return {
            'dates': ndvi_data['dates'],
            'ndmi': ndmi_values,
            'mean': np.mean(ndmi_values),
            'std': np.std(ndmi_values),
            'min': np.min(ndmi_values),
            'max': np.max(ndmi_values)
        }
    
    def get_all_indices(self, region, start_date, end_date):
        """Get all vegetation indices together"""
        ndvi = self.get_ndvi_data(region, start_date, end_date)
        evi = self.get_evi_data(region, start_date, end_date)
        ndmi = self.get_ndmi_data(region, start_date, end_date)
        
        return {
            'ndvi': ndvi,
            'evi': evi,
            'ndmi': ndmi,
            'region': region['name'],
            'start_date': start_date,
            'end_date': end_date
        }
    
    def get_spatial_data(self, region):
        """
        Generate mock spatial data for map display
        Returns grid of NDVI values across the region
        """
        # Create a grid
        lats = np.linspace(region['south'], region['north'], 20)
        lons = np.linspace(region['west'], region['east'], 20)
        
        # Generate realistic spatial pattern
        spatial_ndvi = []
        for lat in lats:
            row = []
            for lon in lons:
                # Add some spatial structure (higher in certain areas)
                base_value = 0.5
                lat_effect = 0.2 * np.sin((lat - region['south']) * np.pi / (region['north'] - region['south']))
                lon_effect = 0.1 * np.cos((lon - region['west']) * np.pi / (region['east'] - region['west']))
                noise = np.random.normal(0, 0.1)
                
                ndvi = max(0.1, min(0.9, base_value + lat_effect + lon_effect + noise))
                row.append(ndvi)
            spatial_ndvi.append(row)
        
        return {
            'lats': lats.tolist(),
            'lons': lons.tolist(),
            'ndvi_grid': spatial_ndvi
        }
    
    def assess_soil_health(self, region, start_date, end_date):
        """
        Comprehensive soil health assessment
        """
        data = self.get_all_indices(region, start_date, end_date)
        
        # Calculate resilience score (based on dry vs wet season performance)
        ndvi_values = data['ndvi']['ndvi']
        dry_season_avg = np.mean(ndvi_values[:len(ndvi_values)//4])  # First quarter
        wet_season_avg = np.mean(ndvi_values[len(ndvi_values)//2:3*len(ndvi_values)//4])  # Middle
        
        resilience_score = (dry_season_avg / wet_season_avg) * 100 if wet_season_avg > 0 else 0
        
        # Overall health score (0-100)
        health_score = (
            data['ndvi']['mean'] * 40 +  # NDVI weight
            data['evi']['mean'] * 30 +   # EVI weight
            data['ndmi']['mean'] * 20 +  # Moisture weight
            (resilience_score / 100) * 10  # Resilience weight
        )
        
        return {
            'overall_health_score': round(health_score, 2),
            'resilience_score': round(resilience_score, 2),
            'vegetation_vigor': round(data['ndvi']['mean'], 3),
            'moisture_retention': round(data['ndmi']['mean'], 3),
            'trend': 'improving' if np.mean(ndvi_values[-10:]) > np.mean(ndvi_values[:10]) else 'stable',
            'data': data
        }
