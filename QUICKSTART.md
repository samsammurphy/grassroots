# Quick Start Guide

## 🚀 Running the Application

### Option 1: Local Development with Poetry

1. **Install dependencies:**
   ```bash
   poetry install
   ```

2. **Run the application:**
   ```bash
   poetry run python app.py
   ```

3. **Open your browser:**
   Navigate to http://localhost:8080

### Option 2: Docker Container (Production)

1. **Build the Docker image:**
   ```bash
   docker build -t grassroots-map .
   ```

2. **Run the container:**
   ```bash
   docker run -p 8080:8080 grassroots-map
   ```

3. **Open your browser:**
   Navigate to http://localhost:8080

## 📊 Data Source

The application fetches data from this Google Sheet:
https://docs.google.com/spreadsheets/d/1xdtknrQx-YDIMRnE2vmlcpHGyxkuHw5GB7q-kHuCByE/edit

**Required columns:**
- `City or Town` - The name of the city/town
- `Contact` - URL to the community contact page

## 🗺️ How It Works

1. **Data Fetching**: The app fetches CSV data from the Google Sheet
2. **Geocoding**: Each city/town is geocoded to latitude/longitude using Nominatim (OpenStreetMap)
3. **Caching**: Geocoded results are cached in-memory to avoid rate limiting
4. **Display**: Locations are displayed on an interactive Leaflet map
5. **Interaction**: Click any marker to see the city name and contact link

## 🔍 API Endpoints

- `GET /` - Main map interface
- `GET /api/locations` - JSON API returning all geocoded locations
- `GET /health` - Health check endpoint (returns `{"status": "healthy"}`)

## ⚙️ Configuration

### Geocoding Rate Limiting
Nominatim requires 1 second between requests. The app handles this automatically with:
- 1-second delay between geocoding requests
- In-memory caching of results
- Graceful error handling

### Google Sheet URL
To use a different Google Sheet, update the `SHEET_ID` in `app.py`:
```python
SHEET_ID = "your-sheet-id-here"
```

## 🐛 Troubleshooting

### Geocoding fails for some locations
- Ensure city/town names are spelled correctly
- Try adding more context (e.g., "Bristol, UK" instead of just "Bristol")
- Check Nominatim service status at https://nominatim.openstreetmap.org/

### No markers appear on the map
- Check browser console for JavaScript errors
- Verify the Google Sheet is publicly accessible
- Check `/api/locations` endpoint returns data

### Docker container won't start
- Ensure port 8080 is not already in use
- Check Docker logs: `docker logs <container-id>`
- Verify the image built successfully

## 📝 Development Notes

### Project Structure
```
/
├── app.py                 # Flask backend
├── pyproject.toml        # Poetry dependencies
├── Dockerfile            # Container config
├── static/
│   ├── css/style.css     # Custom styling
│   └── js/map.js         # Map initialization
└── templates/
    └── index.html        # Main interface
```

### Adding New Features
- Modify `app.py` for backend changes
- Edit `static/js/map.js` for map behavior
- Update `static/css/style.css` for styling
- Change `templates/index.html` for layout

## 🌍 Technology Stack

- **Backend**: Flask + Python 3.11
- **Geocoding**: Nominatim (OpenStreetMap)
- **Map Library**: Leaflet.js
- **Data**: pandas + Google Sheets
- **Server**: Gunicorn (in Docker)
- **Container**: Docker

## 📜 License

Open source - use freely for grassroots organizing!
