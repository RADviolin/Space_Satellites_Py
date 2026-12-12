#so unfair

from skyfield.api import load

# Download satellite data from CelesTrak
url = "https://celestrak.org/NORAD/elements/gp.php?GROUP=stations&FORMAT=tle"

satellites = load.tle_file(url)

# Display the satellites we downloaded
print(f"Loaded {len(satellites)} satellites:\n")

for satellite in satellites:
    print(satellite.name)


# Find the ISS
iss = next(sat for sat in satellites if sat.name == "ISS (ZARYA)")

# Get the current time
ts = load.timescale()
t = ts.now()

# Calculate the ISS position
geocentric = iss.at(t)

# Get its position in kilometers
position = geocentric.position.km

print("\nISS POSITION")
print(f"X: {position[0]:.2f} km")
print(f"Y: {position[1]:.2f} km")
print(f"Z: {position[2]:.2f} km")


# Convert to latitude, longitude, and altitude
subpoint = geocentric.subpoint()

latitude = subpoint.latitude.degrees
longitude = subpoint.longitude.degrees
altitude = subpoint.elevation.km

print("\nISS GEOGRAPHIC POSITION")
print(f"Latitude: {latitude:.4f}°")
print(f"Longitude: {longitude:.4f}°")
print(f"Altitude: {altitude:.2f} km")
