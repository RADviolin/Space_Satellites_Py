
from skyfield.api import load
import matplotlib.pyplot as plt

# Download satellite data
url = "https://celestrak.org/NORAD/elements/gp.php?GROUP=stations&FORMAT=tle"
satellites = load.tle_file(url)

# Get current time
ts = load.timescale()
t = ts.now()

# Create lists for coordinates and names
latitudes = []
longitudes = []
names = []

# Calculate each satellite's position
for satellite in satellites:
    geocentric = satellite.at(t)
    subpoint = geocentric.subpoint()

    latitudes.append(subpoint.latitude.degrees)
    longitudes.append(subpoint.longitude.degrees)
    names.append(satellite.name)

# Create the map
plt.figure(figsize=(12, 6))

plt.scatter(longitudes, latitudes, s=45)

# Label each satellite
for i in range(len(satellites)):
    plt.annotate(
        names[i],
        (longitudes[i], latitudes[i]),
        fontsize=7
    )

plt.xlim(-180, 180)
plt.ylim(-90, 90)

plt.xlabel("Longitude (degrees)")
plt.ylabel("Latitude (degrees)")
plt.title("Real-Time Satellite Positions")

plt.grid(True)
plt.show()
