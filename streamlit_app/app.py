"""
AQI Prediction App - Live Data from OpenAQ
"""
import streamlit as st
import joblib
import pandas as pd
import folium
from streamlit_folium import st_folium
from utils.openaq import (
    fetch_locations_with_all_params,
    fetch_latest_values,
    convert_to_aqi,
    get_category,
)

# Load the trained model
@st.cache_resource
def load_model():
    return joblib.load("../models/classification/gradient_boosting.joblib")

# Cache locations WITH their AQI data (fetched once on first load)
@st.cache_data(ttl=600, show_spinner=False)
def get_locations_with_aqi(_model):
    """Fetch locations and their AQI predictions - cached for 10 minutes."""
    locations = fetch_locations_with_all_params(limit=1000)
    
    # Fetch AQI data for each location
    enriched_locations = []
    for loc in locations:
        loc_id = loc.get("id")
        loc_copy = dict(loc)  # Make a copy to avoid modifying original
        
        try:
            values = fetch_latest_values(loc_id)
            aqi_values = convert_to_aqi(values)
            
            # Calculate prediction if we have all values
            prediction = None
            cat_name = "Unknown"
            color = "#808080"
            emoji = "❓"
            
            if _model is not None and all(v is not None for v in aqi_values.values()):
                features = pd.DataFrame([[
                    aqi_values["co"],
                    aqi_values["o3"],
                    aqi_values["no2"],
                    aqi_values["pm25"]
                ]], columns=["CO AQI Value", "Ozone AQI Value", "NO2 AQI Value", "PM2.5 AQI Value"])
                
                prediction = _model.predict(features)[0]  # Could be int or string
                result = get_category(prediction)
                if len(result) == 3:
                    cat_name, emoji, color = result
                else:
                    cat_name, emoji = result
                    color = "#808080"
            
            loc_copy["_values"] = values
            loc_copy["_aqi_values"] = aqi_values
            loc_copy["_prediction"] = prediction
            loc_copy["_cat_name"] = cat_name
            loc_copy["_color"] = color
            loc_copy["_emoji"] = emoji
        except Exception as e:
            loc_copy["_values"] = {}
            loc_copy["_aqi_values"] = {}
            loc_copy["_prediction"] = None
            loc_copy["_cat_name"] = "Error"
            loc_copy["_color"] = "#808080"
            loc_copy["_emoji"] = "❌"
            loc_copy["_error"] = str(e)
        
        enriched_locations.append(loc_copy)
    
    return enriched_locations

st.set_page_config(page_title="AQI Prediction", page_icon="🌍", layout="wide")
st.title("🌍 AQI Prediction System")
st.write("Predict AQI Category using live data from OpenAQ")

# Load model
try:
    model = load_model()
    st.sidebar.success("Model loaded")
except Exception as e:
    st.sidebar.error(f"Model not found: {e}")
    model = None

# Auto-fetch locations with AQI on app start (cached)
with st.spinner("Loading locations and AQI data (first load may take a minute)..."):
    try:
        locations = get_locations_with_aqi(model)
        if locations:
            st.sidebar.success(f"Found {len(locations)} locations")
        else:
            st.sidebar.warning("No locations found")
    except Exception as e:
        st.sidebar.error(f"Error: {e}")
        locations = []

# Main content
if locations:
    # Create map centered on average coordinates
    lats = [loc.get("coordinates", {}).get("latitude", 0) for loc in locations]
    lons = [loc.get("coordinates", {}).get("longitude", 0) for loc in locations]
    center_lat = sum(lats) / len(lats)
    center_lon = sum(lons) / len(lons)
    
    m = folium.Map(location=[center_lat, center_lon], zoom_start=2)
    
    # Add colored circle markers using cached AQI data
    for loc in locations:
        coords = loc.get("coordinates", {})
        lat = coords.get("latitude")
        lon = coords.get("longitude")
        name = loc.get("name", "Unknown")
        country = loc.get("country", {}).get("name", "Unknown")
        
        # Get cached prediction data
        cat_name = loc.get("_cat_name", "Unknown")
        color = loc.get("_color", "#808080")
        prediction = loc.get("_prediction", "N/A")
        
        if lat and lon:
            popup_html = f"<b>{name}</b><br>{country}<br>Category: {cat_name}<br>Prediction: {prediction}"
            
            folium.CircleMarker(
                location=[lat, lon],
                radius=10,
                popup=folium.Popup(popup_html, max_width=200),
                tooltip=f"{name} - {cat_name}",
                color=color,
                fill=True,
                fill_color=color,
                fill_opacity=0.7,
                weight=2
            ).add_to(m)

    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🗺️ Locations Map")
        st_folium(m, width=700, height=500)
    
    with col2:
        st.subheader("📍 Select Location")
        
        # Create options with index to preserve reference to enriched data
        location_names = [
            f"{loc.get('name', 'Unknown')} ({loc.get('country', {}).get('name', 'Unknown')})"
            for loc in locations
        ]
        
        selected_idx = st.selectbox("Choose:", range(len(locations)), format_func=lambda i: location_names[i])
        selected_loc = locations[selected_idx]
        
        coords = selected_loc.get("coordinates", {})
        st.write(f"**Lat:** {coords.get('latitude')}")
        st.write(f"**Lon:** {coords.get('longitude')}")
        st.write(f"**ID:** {selected_loc.get('id')}")
        
        # Show prediction directly 
        st.markdown("---")
        st.subheader("AQI Prediction")
        
        values = selected_loc.get("_values", {})
        aqi_values = selected_loc.get("_aqi_values", {})
        prediction = selected_loc.get("_prediction")
        cat_name = selected_loc.get("_cat_name", "Unknown")
        emoji = selected_loc.get("_emoji", "❓")
        
        if values:
            st.write("**Raw → AQI Values**")
            st.metric("PM2.5", f"{values.get('pm25')} → {aqi_values.get('pm25')}")
            st.metric("O3", f"{values.get('o3')} → {aqi_values.get('o3')}")
            st.metric("NO2", f"{values.get('no2')} → {aqi_values.get('no2')}")
            st.metric("CO", f"{values.get('co')} → {aqi_values.get('co')}")
            
            if prediction is not None:
                st.markdown(f"### {emoji} {cat_name}")
                st.success(f"Category: **{prediction}**")
            else:
                missing = [k for k, v in aqi_values.items() if v is None]
                st.warning(f"Missing AQI values: {missing}")
        else:
            error = selected_loc.get("_error", "Unknown error")
            st.error(f"Could not fetch data: {error}")
else:
    st.info("No locations available. Please check your connection.")