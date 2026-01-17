
import json

attractions = [
    {"name": "Alcatraz", "lat": 37.82667, "lon": -122.42278},
    {"name": "Golden Gate Bridge", "lat": 37.81972, "lon": -122.47861},
    {"name": "Pier 39", "lat": 37.8100, "lon": -122.4104},
    {"name": "Chinatown", "lat": 37.79417, "lon": -122.40694},
    {"name": "Golden Gate Park", "lat": 37.76972, "lon": -122.47694},
    {"name": "Cable Cars (Cable Car Museum)", "lat": 37.794675, "lon": -122.411396},
    {"name": "Coit Tower", "lat": 37.8025, "lon": -122.40583},
    {"name": "Ferry Building Marketplace", "lat": 37.7955, "lon": -122.3937},
    {"name": "The Presidio", "lat": 37.79806, "lon": -122.46583},
    {"name": "Palace of Fine Arts", "lat": 37.80278, "lon": -122.44833},
    {"name": "Lombard Street", "lat": 37.80194, "lon": -122.41889},
    {"name": "The Painted Ladies", "lat": 37.776384, "lon": -122.434709},
    {"name": "Treasure Island", "lat": 37.825, "lon": -122.371},
    {"name": "Baker Beach", "lat": 37.79437, "lon": -122.48331}
]

# Calculate center of the map
avg_lat = sum(a["lat"] for a in attractions) / len(attractions)
avg_lon = sum(a["lon"] for a in attractions) / len(attractions)

html_template = """<!DOCTYPE html>
<html>
<head>
    <title>San Francisco Trip Planner</title>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.7.1/dist/leaflet.css" integrity="sha512-xodZBNTC5n17Xt2atTPuE1HxjVMSvLVW9ocqUKLsCC5CXdbqCmblAshOMAS6/keqq/sMZMZ19scR4PsZChSR7A==" crossorigin=""/>
    <script src="https://unpkg.com/leaflet@1.7.1/dist/leaflet.js" integrity="sha512-XQoYMqMTK8LvdxXYG3nZ448hOEQiglfqkJs1NOQV44cWnUrBc8PkAOcXy20w0vlaXaVUearIOBhiXZ5V3ynxwA==" crossorigin=""></script>
    <style>
        body {{
            padding: 0;
            margin: 0;
        }}
        html, body, #map {{
            height: 100%;
            width: 100%;
        }}
    </style>
</head>
<body>
    <div id="map"></div>
    <script>
        var map = L.map('map').setView([{center_lat}, {center_lon}], 13);

        L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
            maxZoom: 19,
            attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        }}).addTo(map);

        var attractions = {attractions_json};

        attractions.forEach(function(place) {{
            L.marker([place.lat, place.lon])
                .addTo(map)
                .bindPopup("<b>" + place.name + "</b>");
        }});
    </script>
</body>
</html>
"""

# Format the HTML with data
html_content = html_template.format(
    center_lat=avg_lat,
    center_lon=avg_lon,
    attractions_json=json.dumps(attractions, indent=4)
)

# Write to file
with open("sf_trip.html", "w") as f:
    f.write(html_content)

print("Successfully generated sf_trip.html")
