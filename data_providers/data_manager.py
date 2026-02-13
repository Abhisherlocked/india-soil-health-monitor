"""
Data Manager - Smart switcher
Now defaults to COMPREHENSIVE Earth Engine Provider
"""

from utils.config import USE_MOCK_DATA

# Try comprehensive Earth Engine first
try:
    from data_providers.comprehensive_earth_engine import ComprehensiveEarthEngineProvider
    COMPREHENSIVE_EE_AVAILABLE = True
except Exception as e:
    print(f"⚠️ Comprehensive EE not available: {e}")
    COMPREHENSIVE_EE_AVAILABLE = False

# Fallback to grounded mock if needed
try:
    from data_providers.grounded_mock_data import GroundedMockDataProvider
    GROUNDED_AVAILABLE = True
except:
    GROUNDED_AVAILABLE = False
    from data_providers.mock_data import MockDataProvider


class DataManager:
    """Smart data provider - now with FULL Earth Engine"""
    
    def __init__(self):
        # PRIORITY 1: Use Comprehensive Earth Engine if available
        if not USE_MOCK_DATA and COMPREHENSIVE_EE_AVAILABLE:
            try:
                self.provider = ComprehensiveEarthEngineProvider()
                self.mode = "COMPREHENSIVE EARTH ENGINE"
                print("🛰️ Using FULL Earth Engine with ALL bands and indices!")
                return
            except Exception as e:
                print(f"⚠️ Comprehensive EE failed to initialize: {e}")
        
        # PRIORITY 2: Use grounded mock (real baselines)
        if GROUNDED_AVAILABLE:
            self.provider = GroundedMockDataProvider()
            self.mode = "SATELLITE-GROUNDED DATA"
            print("🛰️ Using satellite-grounded data provider")
        else:
            # PRIORITY 3: Pure mock
            self.provider = MockDataProvider()
            self.mode = "MOCK DATA"
            print("📊 Using mock data provider")
    
    def get_data_source_info(self):
        return {
            'mode': self.mode,
            'provider': self.provider.name,
            'is_mock': self.mode not in ["COMPREHENSIVE EARTH ENGINE"]
        }
    
    # Pass-through methods
    def get_ndvi_data(self, region, start_date, end_date):
        return self.provider.get_ndvi_data(region, start_date, end_date)
    
    def get_evi_data(self, region, start_date, end_date):
        return self.provider.get_evi_data(region, start_date, end_date)
    
    def get_ndmi_data(self, region, start_date, end_date):
        return self.provider.get_ndmi_data(region, start_date, end_date)
    
    def get_all_indices(self, region, start_date, end_date):
        return self.provider.get_all_indices(region, start_date, end_date)
    
    def get_spatial_data(self, region):
        return self.provider.get_spatial_data(region)
    
    def assess_soil_health(self, region, start_date, end_date):
        return self.provider.assess_soil_health(region, start_date, end_date)
