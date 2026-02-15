// Initialize map centered on UK
const map = L.map('map').setView([54.5, -2.5], 6);

// Add OpenStreetMap tile layer
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    maxZoom: 19
}).addTo(map);

// Custom icon (optional - using default for now)
const communityIcon = L.icon({
    iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-green.png',
    shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
    iconSize: [25, 41],
    iconAnchor: [12, 41],
    popupAnchor: [1, -34],
    shadowSize: [41, 41]
});

// Function to show error message
function showError(message) {
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error-message';
    errorDiv.textContent = message;
    document.body.appendChild(errorDiv);

    setTimeout(() => {
        errorDiv.remove();
    }, 5000);
}

// Function to hide loading overlay
function hideLoading() {
    const loading = document.getElementById('loading');
    if (loading) {
        loading.classList.add('hidden');
    }
}

// Fetch locations from API and add markers
fetch('/api/locations')
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(locations => {
        console.log(`Loaded ${locations.length} locations`);

        if (locations.length === 0) {
            showError('No locations found');
            hideLoading();
            return;
        }

        // Add markers for each location
        locations.forEach(location => {
            const marker = L.marker([location.lat, location.lon], {
                icon: communityIcon
            }).addTo(map);

            // Create popup content
            const popupContent = `
                <div class="popup-city">${location.city}</div>
                <a href="${location.contact}" target="_blank" rel="noopener noreferrer" class="popup-contact">
                    Contact Community
                </a>
            `;

            marker.bindPopup(popupContent);
        });

        // Fit map bounds to show all markers
        if (locations.length > 0) {
            const bounds = L.latLngBounds(locations.map(loc => [loc.lat, loc.lon]));
            map.fitBounds(bounds, { padding: [50, 50] });
        }

        hideLoading();
    })
    .catch(error => {
        console.error('Error loading locations:', error);
        showError('Failed to load community locations. Please try again later.');
        hideLoading();
    });
