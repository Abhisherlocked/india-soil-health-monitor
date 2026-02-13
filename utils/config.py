"""
Configuration file for India Soil Health Monitor
Change USE_MOCK_DATA to False when Earth Engine is approved
"""

# ========================================
# CHANGE THIS LINE WHEN EARTH ENGINE IS READY
# ========================================
USE_MOCK_DATA = True  # Set to False when Earth Engine approved
# ========================================

# Project settings
PROJECT_NAME = "India Soil Health & Biodiversity Monitor"
PROJECT_DESCRIPTION = """
Real-time monitoring of soil health indicators across India using satellite data.
Tracking vegetation indices as proxy indicators for below-ground fungal ecosystem health.
"""

# Geographic settings
INDIA_BOUNDS = {
    'name': 'India',
    'north': 35.5,
    'south': 6.5,
    'east': 97.5,
    'west': 68.0,
    'center': [20.5, 78.9]
}

# Regions of interest
REGIONS = {
    "All India": INDIA_BOUNDS,
    "Western Ghats": {
        'name': 'Western Ghats',
        'north': 21.0,
        'south': 8.0,
        'east': 77.5,
        'west': 73.0,
        'center': [14.5, 75.25]
    },
    "Eastern Himalayas": {
        'name': 'Eastern Himalayas',
        'north': 28.5,
        'south': 26.0,
        'east': 92.0,
        'west': 88.0,
        'center': [27.25, 90.0]
    },
    "Deccan Plateau": {
        'name': 'Deccan Plateau',
        'north': 21.0,
        'south': 12.0,
        'east': 80.0,
        'west': 74.0,
        'center': [16.5, 77.0]
    },
    "Indo-Gangetic Plains": {
        'name': 'Indo-Gangetic Plains',
        'north': 30.0,
        'south': 24.0,
        'east': 88.0,
        'west': 75.0,
        'center': [27.0, 81.5]
    }
}

# Vegetation indices thresholds
NDVI_THRESHOLDS = {
    'excellent': 0.7,
    'good': 0.5,
    'moderate': 0.3,
    'poor': 0.1
}

# Color schemes for visualization
COLOR_SCHEMES = {
    'ndvi': ['#8B0000', '#CD5C5C', '#F0E68C', '#90EE90', '#006400'],
    'moisture': ['#8B4513', '#DEB887', '#87CEEB', '#4682B4', '#00008B']
}
