# Grassroots Community Mapping App

A web application to visualize grassroots community groups on an interactive map. The app reads community data from a Google Sheet, geocodes the locations, and displays them on an interactive map where users can click markers to access contact information.

## Features

- 📍 Interactive map showing community locations across the UK
- 🗺️ Uses OpenStreetMap and Leaflet.js (fully open source)
- 🔗 Direct links to community contact pages (Eventbrite, WhatsApp, Meetup, etc.)
- 🐳 Fully containerized with Docker
- 🚀 Production-ready with Gunicorn

## Technology Stack

- **Backend**: Python + Flask
- **Data Processing**: pandas, geopy
- **Geocoding**: Nominatim (OpenStreetMap's free geocoding service)
- **Frontend Map**: Leaflet.js (open source map library)
- **Containerization**: Docker
- **Server**: Gunicorn (production WSGI server)

## Prerequisites

- Python 3.11+
- Poetry (for dependency management)
- Docker (optional, for containerized deployment)

## Local Development

### Install Dependencies

```bash
poetry install
```

### Run the Application

```bash
poetry run python app.py
```

Visit http://localhost:8080 in your browser.

## Docker Deployment

### Build the Docker Image

```bash
docker build -t grassroots-map .
```

### Run the Container

```bash
docker run -p 8080:8080 grassroots-map
```

Visit http://localhost:8080 in your browser.

## Data Source

The application reads data from a Google Sheet with the following columns:
- **City or Town**: Location name (e.g., Bristol, Cambridge, London)
- **Contact**: URL for community contact

The sheet is publicly accessible and fetched in real-time.

## How It Works

1. The Flask backend fetches data from the Google Sheet
2. Each city/town is geocoded using Nominatim (OpenStreetMap's geocoding service)
3. Results are cached to avoid rate limiting
4. The frontend displays an interactive Leaflet map with markers
5. Clicking a marker shows the city name and contact link

## API Endpoints

- `GET /` - Main map interface
- `GET /api/locations` - JSON API returning geocoded locations
- `GET /health` - Health check endpoint

## Rate Limiting

The app uses Nominatim for geocoding, which has a rate limit of 1 request per second. The application implements:
- 1-second delay between geocoding requests
- In-memory caching of geocoded results
- Graceful error handling for failed geocoding

## License

Open source - feel free to use and modify as needed.
