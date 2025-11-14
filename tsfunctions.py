import requests
import pandas as pd
import json

# Contains functions used in examples. 

# Get NOAA defined points from lat/lon. 
# NOAA defines a grid that isn't the same as latitude and longitude. THis funciton takes a lat/lon pair and returns the NOAA gridpoints. 

# Get forecast for a latitude and longitude. 
def get_noaa_points(coords={"latitude": 45.6770, "longitude": -111.0429}):
    """
    Args:
        a dictionary of latitude, longitude.
    
    Returns:
        dict: {gridX, and gridY} for NOAA
    """

    latitude = coords['latitude']
    longitude = coords['longitude']

    base_url = 'https://api.weather.gov'
    
    # Step 1: Get the points for the latitude, longitude. 
    points_url = f'https://api.weather.gov/points/{latitude},{longitude}'

    try:
        response = requests.get(points_url)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        points = response.json()

        return {points['properties']['gridX'],points['properties']['gridY']}
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None
    except KeyError as e:
        print(f"Unexpected API response format: {e}")
        return None

# Get all active weather alerts. 
# Args are a state abbreviation or maritime zone. 
# Available values : AL, AK, AS, AR, AZ, CA, CO,
#  CT, DE, DC, FL, GA, GU, HI, ID, IL, IN, IA, KS, KY, LA, 
# ME, MD, MA, MI, MN, MS, MO, MT, NE, NV, NH, NJ, NM, NY, 
# NC, ND, OH, OK, OR, PA, PR, RI, SC, SD, TN, TX, UT, 
# VT, VI, VA, WA, WV, WI, WY, MP, PW, FM, MH

def get_weather_alerts(state="MT"):
    
    base_url = 'https://api.weather.gov'
    
    # Step 1: Get the points for the latitude, longitude. 
    alerts_url = f'https://api.weather.gov/alerts/active/area/{state}'

    try:
        response = requests.get(alerts_url)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        alerts = response.json()

        return alerts
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None
    except KeyError as e:
        print(f"Unexpected API response format: {e}")
        return None

# Get forecast for a latitude and longitude. 
def get_weather_forecast(coords={"latitude": 45.6770, "longitude": -111.0429}):
    """
    Fetches the current weather forecast a latitude and longitude.
    
    Args:
        a dictionary of latitude, longitude.
    
    Returns:
        dict: The parsed JSON response from the API, or None if an error occurs.
    """

    latitude = coords['latitude']
    longitude = coords['longitude']

    base_url = 'https://api.weather.gov'
    
    # Step 1: Get the points for the latitude, longitude. 
    points_url = f'https://api.weather.gov/points/{latitude},{longitude}'

    try:
        response = requests.get(points_url)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        points_data = response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None
    except KeyError as e:
        print(f"Unexpected API response format: {e}")
        return None
    
    # Step 2: Get the forecast. 
    newurl_forecast = points_data['properties']['forecast']
    newurl_hourlydata = points_data['properties']['forecastHourly']

    # This pulls the data and transforms it into a pandas dataframe. 

    try:
        response = requests.get(newurl_forecast)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        forecast_data = response.json()
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None
    except KeyError as e:
        print(f"Unexpected API response format: {e}")
        return None
    
    try:

        # Turn into a pandas dataframe. 
        forecastdf = pd.DataFrame(forecast_data['properties']['periods']).set_index('number')
        return forecastdf
    
    except KeyError as e:
        print(f"Could not transform the API call in a pandas dataframe: {e}")



