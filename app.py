import io
import logging
from time import sleep
from flask import Flask, render_template, jsonify
import pandas as pd
import requests
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut, GeocoderServiceError

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Google Sheet configuration
SHEET_ID = "1xdtknrQx-YDIMRnE2vmlcpHGyxkuHw5GB7q-kHuCByE"
SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid=0"

# Geocoding cache
geocode_cache = {}

# Initialize geocoder
geolocator = Nominatim(user_agent="grassroots-mapping-app")


def fetch_sheet_data():
    """Fetch data from Google Sheet."""
    try:
        response = requests.get(SHEET_URL, timeout=10)
        response.raise_for_status()
        df = pd.read_csv(io.StringIO(response.text))
        logger.info(f"Successfully fetched {len(df)} rows from Google Sheet")
        return df
    except Exception as e:
        logger.error(f"Error fetching Google Sheet: {e}")
        return None


def geocode_location(city_name):
    """Geocode a city name to lat/lon coordinates with caching."""
    # Check cache first
    if city_name in geocode_cache:
        logger.info(f"Using cached geocode for {city_name}")
        return geocode_cache[city_name]

    # Add UK bias for better results
    query = f"{city_name}, UK"

    try:
        # Rate limiting - Nominatim requires 1 second between requests
        sleep(1)

        location = geolocator.geocode(query)

        if location:
            result = {
                'lat': location.latitude,
                'lon': location.longitude
            }
            geocode_cache[city_name] = result
            logger.info(f"Successfully geocoded {city_name}: {result}")
            return result
        else:
            logger.warning(f"Could not geocode {city_name}")
            return None

    except (GeocoderTimedOut, GeocoderServiceError) as e:
        logger.error(f"Geocoding error for {city_name}: {e}")
        return None


@app.route('/')
def index():
    """Serve the main map interface."""
    return render_template('index.html')


@app.route('/api/locations')
def get_locations():
    """API endpoint to fetch and geocode community locations."""
    # Fetch data from Google Sheet
    df = fetch_sheet_data()

    if df is None:
        return jsonify({'error': 'Failed to fetch data from Google Sheet'}), 500

    # Check for required columns
    if 'City or Town' not in df.columns or 'Contact' not in df.columns:
        return jsonify({'error': 'Invalid sheet format. Expected "City or Town" and "Contact" columns'}), 500

    locations = []

    for _, row in df.iterrows():
        city = row['City or Town']
        contact = row['Contact']

        # Skip empty rows
        if pd.isna(city) or pd.isna(contact):
            continue

        # Geocode the city
        coords = geocode_location(str(city).strip())

        if coords:
            locations.append({
                'city': str(city).strip(),
                'contact': str(contact).strip(),
                'lat': coords['lat'],
                'lon': coords['lon']
            })
        else:
            logger.warning(f"Skipping {city} - geocoding failed")

    logger.info(f"Returning {len(locations)} geocoded locations")
    return jsonify(locations)


@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy'}), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
