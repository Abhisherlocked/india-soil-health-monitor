"""
Configuration file for India Soil Health Monitor
NOW WITH ACTUAL GEOGRAPHIC BOUNDARIES
"""

# ========================================
# CHANGE THIS LINE WHEN EARTH ENGINE IS READY
# ========================================
USE_MOCK_DATA = False  # Set to False when Earth Engine approved
# ========================================

# Project settings
PROJECT_NAME = "India Soil Health & Biodiversity Monitor"
PROJECT_DESCRIPTION = """
Real-time monitoring of soil health indicators across India using satellite data.
Tracking vegetation indices as proxy indicators for below-ground fungal ecosystem health.
"""

# Geographic settings with ACTUAL boundaries
INDIA_BOUNDS = {
    'name': 'India',
    'north': 35.5,
    'south': 6.5,
    'east': 97.5,
    'west': 68.0,
    'center': [20.5, 78.9]
}

# Regions with REAL geographic constraints
REGIONS = {
    "All India": {
        'name': 'All India',
        'north': 35.5,
        'south': 6.5,
        'east': 97.5,
        'west': 68.0,
        'center': [20.5, 78.9],
        # Major biodiversity hotspots across India
        'key_areas': [
            {'name': 'Western Ghats', 'lat': 14.5, 'lon': 75.25},
            {'name': 'Eastern Himalayas', 'lat': 27.25, 'lon': 90.0},
            {'name': 'Northeast Forests', 'lat': 26.0, 'lon': 93.0},
            {'name': 'Central Highlands', 'lat': 23.0, 'lon': 80.0},
            {'name': 'Thar Desert Edge', 'lat': 27.0, 'lon': 72.0},
            {'name': 'Sundarbans', 'lat': 22.0, 'lon': 89.0},
            {'name': 'Deccan Plateau', 'lat': 16.5, 'lon': 77.0},
            {'name': 'Indo-Gangetic Plains', 'lat': 27.0, 'lon': 81.5},
        ],
        'terrain_type': 'mixed',
        'elevation_range': [0, 8586]
    },
    
    "Western Ghats": {
        'name': 'Western Ghats',
        # Actual Western Ghats mountain range coordinates
        'north': 21.0,
        'south': 8.0,
        'east': 77.5,
        'west': 73.0,
        'center': [14.5, 75.25],
        # Key constraint points (actual geography)
        'key_areas': [
            {'name': 'Sahyadri Mountains (Maharashtra)', 'lat': 18.5, 'lon': 73.5},
            {'name': 'Nilgiri Hills (Tamil Nadu)', 'lat': 11.4, 'lon': 76.7},
            {'name': 'Anamalai Hills (Kerala)', 'lat': 10.5, 'lon': 77.0},
            {'name': 'Agasthyamalai (Kerala-TN)', 'lat': 8.6, 'lon': 77.3},
            {'name': 'Kudremukh (Karnataka)', 'lat': 13.2, 'lon': 75.0},
            {'name': 'Silent Valley (Kerala)', 'lat': 11.1, 'lon': 76.4},
        ],
        'terrain_type': 'mountain_range',
        'elevation_range': [500, 2695]
    },
    
    "Eastern Himalayas": {
        'name': 'Eastern Himalayas',
        'north': 29.0,
        'south': 26.0,
        'east': 95.0,
        'west': 87.5,
        'center': [27.5, 91.0],
        'key_areas': [
            {'name': 'Kangchenjunga (Sikkim)', 'lat': 27.7, 'lon': 88.1},
            {'name': 'Darjeeling Hills', 'lat': 27.0, 'lon': 88.3},
            {'name': 'Arunachal Highlands', 'lat': 28.2, 'lon': 94.7},
            {'name': 'Khangchendzonga NP', 'lat': 27.6, 'lon': 88.2},
            {'name': 'Namdapha (Arunachal)', 'lat': 27.5, 'lon': 96.4},
            {'name': 'Eaglenest (Arunachal)', 'lat': 27.1, 'lon': 92.4},
        ],
        'terrain_type': 'high_mountains',
        'elevation_range': [1000, 8586]
    },
    
    "Deccan Plateau": {
        'name': 'Deccan Plateau',
        'north': 21.5,
        'south': 11.5,
        'east': 80.5,
        'west': 73.5,
        'center': [16.5, 77.0],
        'key_areas': [
            {'name': 'Hyderabad Plateau', 'lat': 17.4, 'lon': 78.5},
            {'name': 'Mysore Plateau', 'lat': 12.3, 'lon': 76.6},
            {'name': 'Maharashtra Plateau', 'lat': 19.5, 'lon': 75.8},
            {'name': 'Bellary Hills', 'lat': 15.1, 'lon': 76.9},
            {'name': 'Bidar Plateau', 'lat': 17.9, 'lon': 77.5},
            {'name': 'Gulbarga Region', 'lat': 17.3, 'lon': 76.8},
        ],
        'terrain_type': 'plateau',
        'elevation_range': [300, 1000]
    },
    
    "Indo-Gangetic Plains": {
        'name': 'Indo-Gangetic Plains',
        'north': 30.5,
        'south': 24.0,
        'east': 88.5,
        'west': 74.5,
        'center': [27.0, 81.5],
        'key_areas': [
            {'name': 'Punjab Plains (Ludhiana)', 'lat': 30.9, 'lon': 75.8},
            {'name': 'Haryana Plains (Karnal)', 'lat': 29.7, 'lon': 76.9},
            {'name': 'UP Plains (Lucknow)', 'lat': 26.8, 'lon': 80.9},
            {'name': 'Bihar Plains (Patna)', 'lat': 25.6, 'lon': 85.1},
            {'name': 'West Bengal Plains (Malda)', 'lat': 25.0, 'lon': 88.1},
            {'name': 'Terai Region (Nepal Border)', 'lat': 27.5, 'lon': 84.0},
        ],
        'terrain_type': 'plains',
        'elevation_range': [0, 300]
    }
}

# Vegetation indices thresholds
NDVI_THRESHOLDS = {
    'excellent': 0.7,
    'good': 0.5,
    'moderate': 0.3,
    'poor': 0.1
}

# BEST SENTINEL-2 BANDS FOR SOIL HEALTH ANALYSIS
SENTINEL_BANDS = {
    'vegetation': {
        'NDVI': {'bands': ['B8', 'B4'], 'formula': '(NIR - Red) / (NIR + Red)'},
        'EVI': {'bands': ['B8', 'B4', 'B2'], 'formula': '2.5 * ((NIR - Red) / (NIR + 6*Red - 7.5*Blue + 1))'},
        'SAVI': {'bands': ['B8', 'B4'], 'formula': '((NIR - Red) / (NIR + Red + 0.5)) * 1.5'},
        'MSAVI': {'bands': ['B8', 'B4'], 'formula': '(2*NIR + 1 - sqrt((2*NIR+1)^2 - 8*(NIR-Red))) / 2'}
    },
    'moisture': {
        'NDMI': {'bands': ['B8', 'B11'], 'formula': '(NIR - SWIR1) / (NIR + SWIR1)'},
        'NDWI': {'bands': ['B3', 'B8'], 'formula': '(Green - NIR) / (Green + NIR)'}
    },
    'soil': {
        'BSI': {'bands': ['B11', 'B4', 'B2', 'B8'], 'formula': 'Bare Soil Index'},
        'NDBI': {'bands': ['B11', 'B8'], 'formula': 'Normalized Difference Built-up Index'}
    }
}

# Band wavelengths for reference
BAND_INFO = {
    'B2': {'name': 'Blue', 'wavelength': '490 nm', 'resolution': '10m'},
    'B3': {'name': 'Green', 'wavelength': '560 nm', 'resolution': '10m'},
    'B4': {'name': 'Red', 'wavelength': '665 nm', 'resolution': '10m'},
    'B8': {'name': 'NIR', 'wavelength': '842 nm', 'resolution': '10m'},
    'B11': {'name': 'SWIR1', 'wavelength': '1610 nm', 'resolution': '20m'},
    'B12': {'name': 'SWIR2', 'wavelength': '2190 nm', 'resolution': '20m'}
}

# Color schemes for visualization
COLOR_SCHEMES = {
    'ndvi': ['#8B0000', '#CD5C5C', '#F0E68C', '#90EE90', '#006400'],
    'moisture': ['#8B4513', '#DEB887', '#87CEEB', '#4682B4', '#00008B'],
    'soil': ['#4B0082', '#8B008B', '#FF1493', '#FF69B4', '#FFB6C1']
}
