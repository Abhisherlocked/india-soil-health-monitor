from data_providers.comprehensive_earth_engine import ComprehensiveEarthEngineProvider
from utils.config import REGIONS

provider = ComprehensiveEarthEngineProvider()

# Test with Western Ghats
region = REGIONS['Western Ghats']
start_date = '2024-01-01'
end_date = '2024-12-31'

print("Fetching comprehensive data...")
data = provider.assess_soil_health(region, start_date, end_date)

print(f"✅ Got data!")
print(f"Overall health score: {data['overall_health_score']:.1f}")
print(f"NDVI mean: {data['vegetation_vigor']:.3f}")
print(f"NDMI mean: {data['moisture_retention']:.3f}")
print(f"Number of monthly composites: {data['data_quality']['num_months']}")
print(f"Data confidence: {data['data_quality']['confidence']}")

# Check advanced indices
if 'advanced_indices' in data['data']:
    print(f"✅ Got {len(data['data']['advanced_indices'])} advanced indices!")
    print(f"Available: {list(data['data']['advanced_indices'].keys())}")
