"""
OpenAQ API utilities for fetching air quality data.
"""
import requests

OPENAQ_API_KEY = "9b97877bfd4bcd4a608907bebcee7d59c882383b2b1a8c5ed1348364aa5c8a12"
REQUIRED_PARAMS = ["pm25", "o3", "no2", "co"]

# EPA AQI Breakpoints for each pollutant (from official EPA table)
AQI_BREAKPOINTS = {
    "o3": [  # ppm (8-hour) - Ozone
        (0.000, 0.059, 0, 50),
        (0.060, 0.075, 51, 100),
        (0.076, 0.095, 101, 150),
        (0.096, 0.115, 151, 200),
        (0.116, 0.374, 201, 300),
    ],
    "pm25": [  # µg/m³ - PM2.5
        (0.0, 15.4, 0, 50),
        (15.5, 40.4, 51, 100),
        (40.5, 65.4, 101, 150),
        (65.5, 150.4, 151, 200),
        (150.5, 250.4, 201, 300),
        (250.5, 350.4, 301, 400),
        (350.5, 500.4, 401, 500),
    ],
    "co": [  # ppm - Carbon Monoxide
        (0.0, 4.4, 0, 50),
        (4.5, 9.4, 51, 100),
        (9.5, 12.4, 101, 150),
        (12.5, 15.4, 151, 200),
        (15.5, 30.4, 201, 300),
        (30.5, 40.4, 301, 400),
        (40.5, 50.4, 401, 500),
    ],
    "no2": [  # ppm - Nitrogen Dioxide
        (0.00, 0.64, 0, 50),       # 0-50: no breakpoint in table, using 0
        (0.65, 1.24, 201, 300),    # Only defined for 201-300
        (1.25, 1.64, 301, 400),
        (1.65, 2.04, 401, 500),
    ],
}

# AQI Categories
AQI_CATEGORIES = {
    0: ("Good", "🟢", "#00e400"),
    1: ("Moderate", "🟡", "#ffff00"),
    2: ("Unhealthy for Sensitive Groups", "🟠", "#ff7e00"),
    3: ("Unhealthy", "🔴", "#ff0000"),
    4: ("Very Unhealthy", "🟣", "#8f3f97"),
    5: ("Hazardous", "⚫", "#7e0023")
}


def fetch_locations_with_all_params(limit=1000):
    """
    Fetch locations worldwide that have all 4 required pollutant sensors.
    Required: PM2.5, O3, NO2, CO
    
    Returns list of locations with their latest sensor values.
    """
    base_url = "https://api.openaq.org/v3/locations"
    headers = {"X-API-Key": OPENAQ_API_KEY}
    params = {"limit": limit}
    
    response = requests.get(base_url, headers=headers, params=params, timeout=30)
    response.raise_for_status()
    locations = response.json().get("results", [])
    
    filtered = []
    for loc in locations:
        sensors = loc.get("sensors", [])
        param_names = set()
        for s in sensors:
            p = s.get("parameter", {})
            name = p.get("name", "").lower()
            param_names.add(name)
        
        # Check if location has ALL 4 required params
        has_all = all(p in param_names for p in REQUIRED_PARAMS)
        
        if has_all:
            filtered.append(loc)
    
    return filtered


def fetch_latest_values(location_id):
    """
    Fetch latest measurement values for a specific location.
    Returns dict with pollutant values: {pm25, o3, no2, co}
    """
    headers = {"X-API-Key": OPENAQ_API_KEY}
    
    # Step 1: Get location details to map sensor IDs to parameter names
    loc_url = f"https://api.openaq.org/v3/locations/{location_id}"
    loc_response = requests.get(loc_url, headers=headers, timeout=30)
    loc_response.raise_for_status()
    loc_data = loc_response.json()
    
    # Build sensor_id -> parameter_name mapping
    sensor_to_param = {}
    results = loc_data.get("results", [])
    for loc in results:
        sensors = loc.get("sensors", [])
        for sensor in sensors:
            sensor_id = sensor.get("id")
            param = sensor.get("parameter", {})
            param_name = param.get("name", "").lower()
            if sensor_id and param_name in REQUIRED_PARAMS:
                sensor_to_param[sensor_id] = param_name
    
    # Step 2: Get latest values
    latest_url = f"https://api.openaq.org/v3/locations/{location_id}/latest"
    latest_response = requests.get(latest_url, headers=headers, timeout=30)
    latest_response.raise_for_status()
    latest_data = latest_response.json()
    
    # Step 3: Match sensor IDs to get values
    values = {}
    for item in latest_data.get("results", []):
        sensor_id = item.get("sensorsId")
        value = item.get("value")
        
        if sensor_id in sensor_to_param and value is not None:
            param_name = sensor_to_param[sensor_id]
            values[param_name] = value
    
    return values


def calc_aqi(pollutant, concentration):
    """
    Convert raw concentration to AQI value using EPA breakpoints.
    
    Args:
        pollutant: One of 'pm25', 'o3', 'no2', 'co'
        concentration: Raw concentration value
    
    Returns:
        AQI value (0-500) or None if invalid
    """
    if concentration is None or concentration < 0:
        return None
    
    breakpoints = AQI_BREAKPOINTS.get(pollutant, [])
    
    for c_low, c_high, aqi_low, aqi_high in breakpoints:
        if c_low <= concentration <= c_high:
            aqi = ((aqi_high - aqi_low) / (c_high - c_low)) * (concentration - c_low) + aqi_low
            return round(aqi)
    
    # If above max breakpoint, cap at 500
    if breakpoints and concentration > breakpoints[-1][1]:
        return 500
    
    return None


def convert_to_aqi(values):
    """
    Convert raw pollutant values to AQI values.
    
    Args:
        values: Dict with keys 'pm25', 'o3', 'no2', 'co'
    
    Returns:
        Dict with AQI values for each pollutant
    """
    return {
        "pm25": calc_aqi("pm25", values.get("pm25")),
        "o3": calc_aqi("o3", values.get("o3")),
        "no2": calc_aqi("no2", values.get("no2")),
        "co": calc_aqi("co", values.get("co")),
    }


def get_category(prediction):
    """
    Get AQI category name, emoji, and color from prediction.
    
    Args:
        prediction: Category index (0-5) or category name string
    
    Returns:
        Tuple of (category_name, emoji, color)
    """
    # If prediction is a string (category name), map it to the right values
    if isinstance(prediction, str):
        category_map = {
            "Good": (0, "Good", "🟢", "#00e400"),
            "Moderate": (1, "Moderate", "🟡", "#ffff00"),
            "Unhealthy for Sensitive Groups": (2, "Unhealthy for Sensitive Groups", "🟠", "#ff7e00"),
            "Unhealthy": (3, "Unhealthy", "🔴", "#ff0000"),
            "Very Unhealthy": (4, "Very Unhealthy", "🟣", "#8f3f97"),
            "Hazardous": (5, "Hazardous", "⚫", "#7e0023"),
        }
        if prediction in category_map:
            _, name, emoji, color = category_map[prediction]
            return (name, emoji, color)
        return ("Unknown", "❓", "#808080")
    
    # If prediction is numeric index
    return AQI_CATEGORIES.get(prediction, ("Unknown", "❓", "#808080"))

