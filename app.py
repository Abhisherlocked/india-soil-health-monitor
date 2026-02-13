"""
India Soil Health & Biodiversity Monitor
Main Streamlit Application
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import folium
from streamlit_folium import st_folium

from data_providers.data_manager import DataManager
from utils.config import REGIONS, PROJECT_NAME, PROJECT_DESCRIPTION, NDVI_THRESHOLDS

# Page configuration
st.set_page_config(
    page_title="India Soil Health Monitor",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #2E7D32;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #558B2F;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #F1F8E9;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #66BB6A;
    }
    .info-box {
        background-color: #E3F2FD;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #42A5F5;
    }
    .warning-box {
        background-color: #FFF3E0;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #FFA726;
    }
</style>
""", unsafe_allow_html=True)

# Initialize data manager
@st.cache_resource
def get_data_manager():
    return DataManager()

data_manager = get_data_manager()

# Header
st.markdown(f'<div class="main-header">🌱 {PROJECT_NAME}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sub-header">{PROJECT_DESCRIPTION}</div>', unsafe_allow_html=True)

# Data source info with detailed metadata
data_source = data_manager.get_data_source_info()

# Try to get provider-specific metadata if available
try:
    provider_info = data_manager.provider.get_data_source_info()
    
    if provider_info.get('earth_engine_available') and provider_info.get('last_fetch_time'):
        # Real satellite data is being used!
        st.success(f"""
        🛰️ **Live Satellite Data Active**
        - **Source**: {provider_info.get('last_fetch_source', 'Sentinel-2')}
        - **Last Updated**: {provider_info.get('last_fetch_time')}
        - **Status**: Using real Earth Engine baselines with seasonal modeling
        """)
    elif provider_info.get('earth_engine_available'):
        st.info(f"""
        🛰️ **Earth Engine Connected** (Fetching baseline data...)
        - Real satellite data will be displayed once baseline is fetched
        """)
    else:
        st.warning(f"""
        📊 **Demo Mode** - Using Estimated Baselines
        - Earth Engine connection unavailable
        - Data based on regional ecological estimates
        """)
except:
    # Fallback to original display
    if data_source['is_mock']:
        st.info(f"📊 **Demo Mode**: Currently using simulated data for demonstration.")
    else:
        st.success(f"🛰️ **Live Data**: Connected to {data_source['provider']}")

# Sidebar controls
st.sidebar.header("⚙️ Analysis Settings")

# Region selection
region_name = st.sidebar.selectbox(
    "📍 Select Region",
    options=list(REGIONS.keys()),
    index=0
)
selected_region = REGIONS[region_name]

# Date range
st.sidebar.subheader("📅 Time Period")
col1, col2 = st.sidebar.columns(2)

with col1:
    start_date = st.date_input(
        "Start Date",
        value=datetime.now() - timedelta(days=365),
        max_value=datetime.now()
    )

with col2:
    end_date = st.date_input(
        "End Date",
        value=datetime.now(),
        max_value=datetime.now()
    )

# Info about what we're measuring
with st.sidebar.expander("ℹ️ What Are We Measuring?"):
    st.markdown("""
    **Vegetation Indices as Soil Health Proxies:**
    
    - **NDVI** (Vegetation Health): Healthy soil with good fungal networks supports vigorous plant growth
    
    - **EVI** (Enhanced Vegetation): Better at detecting changes in high-biomass areas like forests
    
    - **NDMI** (Moisture Index): Healthy soil structure (created by fungi) retains moisture better
    
    **Why This Matters:**
    Mycorrhizal fungi and decomposer communities create soil structure, retain water, and support resilient vegetation. By tracking vegetation health, we monitor the invisible fungal networks below ground.
    """)

# About the funga
with st.sidebar.expander("🍄 About Funga & Soil Health"):
    st.markdown("""
    **Without healthy funga, there is no life.**
    
    Mycorrhizal fungi connect tree roots across forests, sharing nutrients and water. Decomposer fungi return organic matter to soil. These invisible networks:
    
    - Build soil structure
    - Sequester carbon
    - Retain water
    - Support biodiversity
    - Enable climate resilience
    
    This tool helps track whether our soils are alive and thriving.
    """)

# Main content area
tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "📈 Trends", "🗺️ Spatial View", "📋 Report"])

# Fetch data with caching
@st.cache_data(ttl=3600)  # Cache for 1 hour
def get_assessment(region_name, start, end):
    return data_manager.assess_soil_health(
        REGIONS[region_name],
        start,
        end
    )

with st.spinner("🛰️ Fetching satellite baseline data..."):
    assessment = get_assessment(
        region_name,
        start_date.strftime('%Y-%m-%d'),
        end_date.strftime('%Y-%m-%d')
    )

# TAB 1: Overview
with tab1:
    st.header(f"Soil Health Overview: {region_name}")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="Overall Health Score",
            value=f"{assessment['overall_health_score']:.1f}/100",
            delta="+2.3 vs last year" if assessment['trend'] == 'improving' else None
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="Vegetation Vigor",
            value=f"{assessment['vegetation_vigor']:.3f}",
            help="NDVI - Higher values indicate healthier vegetation"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="Moisture Retention",
            value=f"{assessment['moisture_retention']:.3f}",
            help="NDMI - Indicates soil's ability to retain water"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="Resilience Score",
            value=f"{assessment['resilience_score']:.1f}%",
            help="How well vegetation maintains health during stress periods"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Health interpretation
    health_score = assessment['overall_health_score']
    if health_score >= 70:
        st.success(f"✅ **Excellent Soil Health**: The {region_name} region shows strong indicators of healthy soil ecosystems with vigorous vegetation and good moisture retention.")
    elif health_score >= 50:
        st.info(f"ℹ️ **Moderate Soil Health**: The {region_name} region shows moderate health indicators. There's room for improvement through conservation practices.")
    else:
        st.warning(f"⚠️ **Soil Health Concerns**: The {region_name} region shows signs of ecosystem stress. Conservation interventions could help restore soil vitality.")
    
    # Show data source for this analysis
    indices_data = assessment['data']
    if 'ndvi' in indices_data:
        ndvi_info = indices_data['ndvi']
        if ndvi_info.get('is_real_satellite'):
            st.success(f"""
            ✅ **This analysis uses real Sentinel-2 satellite data**
            - Baseline NDVI: {ndvi_info.get('baseline', 'N/A'):.3f}
            - Fetched: {ndvi_info.get('fetch_time', 'Just now')}
            - Time series generated from real baseline with seasonal modeling
            """)
        else:
            st.info(f"""
            ℹ️ **Using estimated baseline for this region**
            - Baseline NDVI: {ndvi_info.get('baseline', 'N/A'):.3f}
            - Source: {ndvi_info.get('data_source', 'Regional estimate')}
            """)
    
    # Current status visualization
    st.subheader("Current Vegetation Indices")
    
    # Create gauge charts for current values
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # NDVI Gauge
        fig_ndvi = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = indices_data['ndvi']['mean'],
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "NDVI (Vegetation Health)"},
            delta = {'reference': 0.5},
            gauge = {
                'axis': {'range': [None, 1]},
                'bar': {'color': "#2E7D32"},
                'steps': [
                    {'range': [0, 0.3], 'color': "#FFCDD2"},
                    {'range': [0.3, 0.5], 'color': "#FFF9C4"},
                    {'range': [0.5, 0.7], 'color': "#C8E6C9"},
                    {'range': [0.7, 1], 'color': "#66BB6A"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 0.7
                }
            }
        ))
        fig_ndvi.update_layout(height=300)
        st.plotly_chart(fig_ndvi, use_container_width=True)
    
    with col2:
        # EVI Gauge
        fig_evi = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = indices_data['evi']['mean'],
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "EVI (Enhanced Vegetation)"},
            gauge = {
                'axis': {'range': [None, 1]},
                'bar': {'color': "#558B2F"},
                'steps': [
                    {'range': [0, 0.25], 'color': "#FFCDD2"},
                    {'range': [0.25, 0.4], 'color': "#FFF9C4"},
                    {'range': [0.4, 0.6], 'color': "#C8E6C9"},
                    {'range': [0.6, 1], 'color': "#66BB6A"}
                ]
            }
        ))
        fig_evi.update_layout(height=300)
        st.plotly_chart(fig_evi, use_container_width=True)
    
    with col3:
        # NDMI Gauge
        fig_ndmi = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = indices_data['ndmi']['mean'],
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "NDMI (Moisture Retention)"},
            gauge = {
                'axis': {'range': [None, 0.6]},
                'bar': {'color': "#1976D2"},
                'steps': [
                    {'range': [0, 0.15], 'color': "#FFCDD2"},
                    {'range': [0.15, 0.3], 'color': "#FFF9C4"},
                    {'range': [0.3, 0.45], 'color': "#BBDEFB"},
                    {'range': [0.45, 0.6], 'color': "#42A5F5"}
                ]
            }
        ))
        fig_ndmi.update_layout(height=300)
        st.plotly_chart(fig_ndmi, use_container_width=True)

# TAB 2: Trends
with tab2:
    st.header("Temporal Trends Analysis")
    
    st.markdown("""
    Track how vegetation health changes over time. Upward trends suggest improving soil health,
    while declining trends may indicate degradation or stress.
    """)
    
    # Time series data
    ndvi_data = indices_data['ndvi']
    evi_data = indices_data['evi']
    ndmi_data = indices_data['ndmi']
    
    # Create combined time series plot
    fig_trends = go.Figure()
    
    fig_trends.add_trace(go.Scatter(
        x=ndvi_data['dates'],
        y=ndvi_data['ndvi'],
        mode='lines+markers',
        name='NDVI (Vegetation)',
        line=dict(color='#2E7D32', width=2),
        marker=dict(size=4)
    ))
    
    fig_trends.add_trace(go.Scatter(
        x=evi_data['dates'],
        y=evi_data['evi'],
        mode='lines+markers',
        name='EVI (Enhanced Veg)',
        line=dict(color='#558B2F', width=2),
        marker=dict(size=4)
    ))
    
    fig_trends.add_trace(go.Scatter(
        x=ndmi_data['dates'],
        y=ndmi_data['ndmi'],
        mode='lines+markers',
        name='NDMI (Moisture)',
        line=dict(color='#1976D2', width=2),
        marker=dict(size=4)
    ))
    
    fig_trends.update_layout(
        title=f"Vegetation & Moisture Indices Over Time - {region_name}",
        xaxis_title="Date",
        yaxis_title="Index Value",
        hovermode='x unified',
        height=500,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    st.plotly_chart(fig_trends, use_container_width=True)
    
    # Statistical summary
    st.subheader("Statistical Summary")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # NDVI stats
        st.markdown("**NDVI Statistics**")
        stats_df = pd.DataFrame({
            'Metric': ['Mean', 'Std Dev', 'Min', 'Max'],
            'Value': [
                f"{ndvi_data['mean']:.3f}",
                f"{ndvi_data['std']:.3f}",
                f"{ndvi_data['min']:.3f}",
                f"{ndvi_data['max']:.3f}"
            ]
        })
        st.dataframe(stats_df, hide_index=True, use_container_width=True)
    
    with col2:
        # NDMI stats
        st.markdown("**NDMI Statistics**")
        stats_df = pd.DataFrame({
            'Metric': ['Mean', 'Std Dev', 'Min', 'Max'],
            'Value': [
                f"{ndmi_data['mean']:.3f}",
                f"{ndmi_data['std']:.3f}",
                f"{ndmi_data['min']:.3f}",
                f"{ndmi_data['max']:.3f}"
            ]
        })
        st.dataframe(stats_df, hide_index=True, use_container_width=True)
    
    # Trend interpretation
    if assessment['trend'] == 'improving':
        st.success("📈 **Positive Trend**: Vegetation indices show improvement over the selected period, suggesting soil health may be improving.")
    else:
        st.info("📊 **Stable Trend**: Vegetation indices remain relatively stable over the selected period.")

# TAB 3: Spatial View
with tab3:
    st.header("Spatial Distribution Map")
    
    st.markdown("""
    Geographic distribution of vegetation health across the selected region.
    **Green = Healthy vegetation/soil** | **Yellow = Good** | **Orange = Moderate** | **Red = Degraded/Stressed**
    
    *Sampling follows actual terrain geography - mountains, plains, or plateau patterns.*
    """)
    
    # Get spatial data
    with st.spinner("Generating realistic spatial map..."):
        spatial_data = data_manager.get_spatial_data(selected_region)
    
    # Check if we have the new format with spatial_points
    if 'spatial_points' in spatial_data:
        # New format: list of {lat, lon, ndvi} dicts
        map_df = pd.DataFrame(spatial_data['spatial_points'])
    else:
        # Old format: convert grid to points
        lats = spatial_data['lats']
        lons = spatial_data['lons']
        ndvi_grid = spatial_data['ndvi_grid']
        
        heatmap_data = []
        if isinstance(ndvi_grid[0], list):  # 2D grid
            for i, lat in enumerate(lats):
                for j, lon in enumerate(lons):
                    if i < len(ndvi_grid) and j < len(ndvi_grid[i]):
                        heatmap_data.append({'lat': lat, 'lon': lon, 'ndvi': ndvi_grid[i][j]})
        else:  # Flat list
            for lat, lon, ndvi in zip(lats, lons, ndvi_grid):
                heatmap_data.append({'lat': lat, 'lon': lon, 'ndvi': ndvi})
        
        map_df = pd.DataFrame(heatmap_data)
    
    # Create two columns
    col1, col2 = st.columns([3, 1])
    
    with col2:
        st.subheader("Legend")
        st.markdown("""
        **NDVI Scale:**
        - 🟢 0.7-1.0: Excellent
        - 🟡 0.5-0.7: Good  
        - 🟠 0.3-0.5: Moderate
        - 🔴 0.0-0.3: Poor
        """)
        
        # Regional statistics
        avg_ndvi = map_df['ndvi'].mean()
        max_ndvi = map_df['ndvi'].max()
        min_ndvi = map_df['ndvi'].min()
        std_ndvi = map_df['ndvi'].std()
        
        st.markdown("**Stats for Region:**")
        st.metric("Average NDVI", f"{avg_ndvi:.3f}")
        st.metric("Max NDVI", f"{max_ndvi:.3f}")
        st.metric("Min NDVI", f"{min_ndvi:.3f}")
        st.metric("Std Dev", f"{std_ndvi:.3f}")
        
        # Pixel count by category
        excellent = len(map_df[map_df['ndvi'] >= 0.7])
        good = len(map_df[(map_df['ndvi'] >= 0.5) & (map_df['ndvi'] < 0.7)])
        moderate = len(map_df[(map_df['ndvi'] >= 0.3) & (map_df['ndvi'] < 0.5)])
        poor = len(map_df[map_df['ndvi'] < 0.3])
        total = len(map_df)
        
        st.markdown("---")
        st.markdown("**Area Distribution:**")
        st.markdown(f"🟢 Excellent: {excellent/total*100:.1f}%")
        st.markdown(f"🟡 Good: {good/total*100:.1f}%")
        st.markdown(f"🟠 Moderate: {moderate/total*100:.1f}%")
        st.markdown(f"🔴 Poor: {poor/total*100:.1f}%")
        
        # Terrain info if available
        terrain = selected_region.get('terrain_type', 'Unknown')
        st.markdown("---")
        st.markdown(f"**Terrain Type:** {terrain.replace('_', ' ').title()}")
    
    with col1:
        # Create SMOOTH density heatmap
        fig = px.density_mapbox(
            map_df,
            lat='lat',
            lon='lon',
            z='ndvi',
            radius=20,  # Adjusted for better blending
            zoom=5.5,
            center={"lat": selected_region['center'][0], "lon": selected_region['center'][1]},
            mapbox_style="open-street-map",
            color_continuous_scale=[
                [0, '#8B0000'],      # Dark red
                [0.15, '#FF0000'],   # Red  
                [0.375, '#FF8C00'],  # Orange
                [0.625, '#FFD700'],  # Gold
                [0.8, '#90EE90'],    # Light green
                [1.0, '#228B22']     # Forest green
            ],
            range_color=[0, 1],
            opacity=0.6,
            title=f"Vegetation Health Heatmap - {region_name}",
            labels={'ndvi': 'NDVI'}
        )
        
        fig.update_layout(
            height=650,
            margin={"r":0,"t":50,"l":0,"b":0},
            coloraxis_colorbar=dict(
                title="NDVI",
                thickness=20,
                len=0.7,
                tickvals=[0.15, 0.4, 0.6, 0.85],
                ticktext=["Poor", "Moderate", "Good", "Excellent"]
            )
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Interpretation based on data and terrain
    terrain_type = selected_region.get('terrain_type', 'mixed')
    
    if avg_ndvi >= 0.7:
        st.success(f"""
        ✅ **Excellent Regional Health**
        The {region_name} region ({terrain_type.replace('_', ' ')}) shows predominantly healthy vegetation (avg NDVI: {avg_ndvi:.3f}), 
        with {excellent/total*100:.1f}% of the area in excellent condition. Strong soil fungal networks likely present.
        """)
    elif avg_ndvi >= 0.5:
        st.info(f"""
        ℹ️ **Good Regional Health**
        The {region_name} region shows good overall vegetation health (avg NDVI: {avg_ndvi:.3f}). 
        Focus conservation efforts on the {poor/total*100:.1f}% of area showing stress (red zones).
        """)
    elif avg_ndvi >= 0.3:
        st.warning(f"""
        ⚠️ **Moderate Regional Health - Intervention Recommended**
        The {region_name} region shows moderate vegetation health (avg NDVI: {avg_ndvi:.3f}). 
        {(moderate+poor)/total*100:.1f}% of the area needs soil restoration interventions.
        """)
    else:
        st.error(f"""
        🚨 **Regional Stress Detected**
        The {region_name} region shows significant vegetation stress (avg NDVI: {avg_ndvi:.3f}). 
        Urgent soil restoration needed in {poor/total*100:.1f}% of the area.
        """)
    
    # Show key areas if available
    if 'key_areas' in selected_region:
        with st.expander("🗺️ View Key Monitoring Areas"):
            st.markdown(f"**Important ecological areas in {region_name}:**")
            for area in selected_region['key_areas']:
                st.markdown(f"- **{area['name']}**: {area['lat']:.2f}°N, {area['lon']:.2f}°E")
    
    # Download options
    st.subheader("Export Data")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📥 Download Spatial Data (CSV)"):
            csv = map_df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"soil_health_spatial_{region_name}_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
    
    with col2:
        if st.button("📊 Download Summary Stats (JSON)"):
            summary = {
                'region': region_name,
                'terrain_type': terrain_type,
                'date': datetime.now().strftime('%Y-%m-%d'),
                'average_ndvi': float(avg_ndvi),
                'std_ndvi': float(std_ndvi),
                'max_ndvi': float(max_ndvi),
                'min_ndvi': float(min_ndvi),
                'area_distribution': {
                    'excellent_pct': float(excellent/total*100),
                    'good_pct': float(good/total*100),
                    'moderate_pct': float(moderate/total*100),
                    'poor_pct': float(poor/total*100)
                },
                'total_sample_points': len(map_df)
            }
            import json
            json_str = json.dumps(summary, indent=2)
            st.download_button(
                label="Download JSON",
                data=json_str,
                file_name=f"summary_{region_name}_{datetime.now().strftime('%Y%m%d')}.json",
                mime="application/json"
            )
        
# TAB 4: Report
with tab4:
    st.header("Automated Soil Health Report")
    
    st.markdown(f"""
    ### Soil Health Assessment Report
    **Region**: {region_name}  
    **Period**: {start_date.strftime('%B %d, %Y')} to {end_date.strftime('%B %d, %Y')}  
    **Generated**: {datetime.now().strftime('%B %d, %Y at %H:%M')}
    
    ---
    
    #### Executive Summary
    
    The {region_name} region shows an overall soil health score of **{assessment['overall_health_score']:.1f}/100**,
    indicating {"excellent" if health_score >= 70 else "moderate" if health_score >= 50 else "concerning"} ecosystem health.
    
    **Key Findings:**
    
    - **Vegetation Vigor (NDVI)**: {assessment['vegetation_vigor']:.3f} - {"Strong vegetation health supported by good soil conditions" if assessment['vegetation_vigor'] > 0.5 else "Moderate vegetation health, room for improvement"}
    
    - **Moisture Retention (NDMI)**: {assessment['moisture_retention']:.3f} - {"Good soil water retention capacity" if assessment['moisture_retention'] > 0.3 else "Limited moisture retention, may indicate degraded soil structure"}
    
    - **Ecosystem Resilience**: {assessment['resilience_score']:.1f}% - {"Vegetation maintains health well during stress periods" if assessment['resilience_score'] > 70 else "Some vulnerability during stress periods"}
    
    - **Trend**: {assessment['trend'].title()} - {"Positive trajectory suggesting conservation efforts may be working" if assessment['trend'] == 'improving' else "Stable conditions, maintain current practices"}
    
    ---
    
    #### What This Means for Soil & Fungal Ecosystems
    
    {"These indicators suggest healthy mycorrhizal fungal networks and active decomposer communities are present and functioning. Soil structure appears good, supporting water retention and nutrient cycling." if health_score >= 70 else "There may be opportunities to improve soil health through practices that support fungal communities, such as reduced tillage, cover cropping, and organic matter additions." if health_score >= 50 else "Soil health appears degraded. Priority interventions could include restoring organic matter, reducing soil disturbance, and establishing perennial vegetation to rebuild fungal networks."}
    
    ---
    
    #### Recommendations
    
    1. **Continue Monitoring**: Track these indices quarterly to detect changes early
    2. **{"Maintain Current Practices" if health_score >= 70 else "Implement Soil Conservation"}**: {"Current land management appears effective" if health_score >= 70 else "Consider agroforestry, cover crops, or reduced tillage"}
    3. **Protect Fungal Networks**: Minimize soil disturbance to preserve mycorrhizal connections
    4. **Focus on Organic Matter**: {"Maintain" if health_score >= 70 else "Increase"} organic inputs to feed decomposer communities
    
    ---
    
    *This report uses satellite-based vegetation indices as proxy indicators for soil health and fungal ecosystem vitality.*
    """)
    
    # Export report
    if st.button("📄 Export Full Report (PDF)"):
        st.info("PDF export functionality will be added in next version. For now, you can print this page as PDF from your browser.")

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**Built by Abhishek Sreenivasan**")
    st.markdown("[LinkedIn](https://linkedin.com/in/abhisheksreenivasan96)")

with col2:
    st.markdown("**Data Source**")
    st.markdown(f"{data_source['mode']}")

with col3:
    st.markdown("**Purpose**")
    st.markdown("Protecting soil & fungal ecosystems")
