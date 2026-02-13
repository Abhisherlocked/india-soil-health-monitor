"""
Data Manager - Smart switcher between mock and real data
This is what makes swapping data sources easy!
"""

from utils.config import USE_MOCK_DATA
from data_providers.mock_data import MockDataProvider

# Try to import Earth Engine provider
try:
    from data_providers.earth_engine_data import EarthEngineDataProvider
    EE_AVAILABLE = True
except:
    EE_AVAILABLE = False

class DataManager:
    """
    Smart data provider that automatically switches between
    mock data and real Earth Engine data
    """
    
    def __init__(self):
        if USE_MOCK_DATA:
            self.provider = MockDataProvider()
            self.mode = "MOCK DATA"
            print("📊 Using Mock Data (Development Mode)")
        else:
            if EE_AVAILABLE:
                try:
                    self.provider = EarthEngineDataProvider()
                    if self.provider.initialized:
                        self.mode = "EARTH ENGINE"
                        print("🛰️  Connected to Google Earth Engine!")
                    else:
                        print("⚠️  Earth Engine not ready, falling back to mock data")
                        self.provider = MockDataProvider()
                        self.mode = "MOCK DATA (Fallback)"
                except Exception as e:
                    print(f"⚠️  Error initializing Earth Engine: {e}")
                    print("📊 Using Mock Data")
                    self.provider = MockDataProvider()
                    self.mode = "MOCK DATA (Fallback)"
            else:
                print("⚠️  Earth Engine not installed, using mock data")
                self.provider = MockDataProvider()
                self.mode = "MOCK DATA"
    
    def get_data_source_info(self):
        """Return info about current data source"""
        return {
            'mode': self.mode,
            'provider': self.provider.name,
            'is_mock': isinstance(self.provider, MockDataProvider)
        }
    
    # Pass through all methods to the active provider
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
