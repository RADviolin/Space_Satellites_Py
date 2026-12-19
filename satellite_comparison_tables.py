
import cartopy.io.shapereader as shpreader
import cartopy.crs as ccrs
from skyfield.api import load
import matplotlib.pyplot as plt
import numpy as np

# Download satellite data
groups = ["stations", "weather", "science"]

satellites = []

for group in groups:

    url = (
        "https://celestrak.org/NORAD/elements/gp.php"
        f"?GROUP={group}&FORMAT=tle"
    )

    group_satellites = load.tle_file(
    url,
    filename=f"{group}.txt",
    reload=False
)

    satellites.extend(group_satellites)

# Display satellite choices
print("\nAVAILABLE SATELLITES")
print("--------------------")

for i, satellite in enumerate(satellites):
    print(f"{i + 1}. {satellite.name}")

# Select first satellite
first_choice = int(input("\nEnter first satellite number: "))
first_satellite = satellites[first_choice - 1]

# Select second satellite
second_choice = int(input("Enter second satellite number: "))
second_satellite = satellites[second_choice - 1]


# Analyze orbital characteristics
def analyze_satellite(satellite, current_time):

    orbit = satellite.model

    # Calculate orbital characteristics
    inclination = orbit.inclo * 180 / 3.141592653589793
    eccentricity = orbit.ecco

    orbital_period = (
        2 * 3.141592653589793
    ) / orbit.no_kozai

    # Calculate current altitude
    geocentric = satellite.at(current_time)
    subpoint = geocentric.subpoint()
    altitude = subpoint.elevation.km

    return inclination, eccentricity, orbital_period, altitude


# Get one time for both satellites
ts = load.timescale()
current_time = ts.now()

# Analyze both satellites
first_data = analyze_satellite(first_satellite, current_time)
second_data = analyze_satellite(second_satellite, current_time)


# Display comparison
print("\nSATELLITE COMPARISON")
print("=" * 55)

print(f"{'PROPERTY':<20}{'SATELLITE 1':<17}{'SATELLITE 2'}")
print("-" * 55)

print(f"{'Name':<20}{first_satellite.name:<17}{second_satellite.name}")
print(f"{'Inclination':<20}{first_data[0]:<17.2f}{second_data[0]:.2f}")
print(f"{'Eccentricity':<20}{first_data[1]:<17.6f}{second_data[1]:.6f}")
print(f"{'Period (min)':<20}{first_data[2]:<17.2f}{second_data[2]:.2f}")
print(f"{'Altitude (km)':<20}{first_data[3]:<17.2f}{second_data[3]:.2f}")



# Create comparison graphs

properties = [
    "Inclination (degrees)",
    "Eccentricity",
    "Orbital Period (minutes)",
    "Altitude (km)"
]

first_values = [
    first_data[0],
    first_data[1],
    first_data[2],
    first_data[3]
]

second_values = [
    second_data[0],
    second_data[1],
    second_data[2],
    second_data[3]
]

# Create four separate graphs
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

fig.patch.set_facecolor("#080808")

fig.suptitle(
    "SATELLITE ORBITAL COMPARISON",
    fontsize=17,
    color="white"
)

for i, ax in enumerate(axes.flat):

    ax.set_facecolor("#151515")

    ax.bar(
        ["Satellite 1", "Satellite 2"],
        [first_values[i], second_values[i]],
        color=["#ff2020", "#0F068A"],
        width=0.5
    )

    ax.set_title(properties[i], color="white", fontsize=11)
    ax.tick_params(colors="white")
    ax.set_ylabel("Value", color="white")

    for spine in ax.spines.values():
        spine.set_color("#8294a8")

    ax.grid(axis="y", color="#555555", linestyle="--", alpha=0.4)

plt.tight_layout(rect=[0, 0, 1, 0.94])

# 3D ORBITAL VISUALIZATION

from mpl_toolkits.mplot3d import Axes3D


# Calculate 3D orbital positions

def get_orbit_positions(satellite, current_time):

    positions_x = []
    positions_y = []
    positions_z = []

    for minute in range(91):

        future_time = ts.tt_jd(
            current_time.tt + minute / 1440
        )

        geocentric = satellite.at(future_time)

        x, y, z = geocentric.position.km

        positions_x.append(x)
        positions_y.append(y)
        positions_z.append(z)

    return positions_x, positions_y, positions_z

# Calculate both orbital paths

first_orbit = get_orbit_positions(first_satellite, current_time)
second_orbit = get_orbit_positions(second_satellite, current_time)

# Create Earth sphere
earth_radius = 6371  # kilometers

u = np.linspace(0, 2 * np.pi, 60)
v = np.linspace(0, np.pi, 60)

x_earth = earth_radius * np.outer(np.cos(u), np.sin(v))
y_earth = earth_radius * np.outer(np.sin(u), np.sin(v))
z_earth = earth_radius * np.outer(np.ones(np.size(u)), np.cos(v))

# Create 3D figure
fig = plt.figure(figsize=(10, 8), facecolor="#080808")
ax = fig.add_subplot(111, projection="3d")

ax.set_facecolor("#080808")

# Draw Earth
ax.plot_surface(
    x_earth,
    y_earth,
    z_earth,
    color="#174477",
    alpha=0.20
)


# Load Earth's coastline data
coastline_file = shpreader.natural_earth(
    resolution="110m",
    category="physical",
    name="coastline"
)

coastlines = shpreader.Reader(coastline_file).geometries()

# Draw coastlines on the 3D Earth
for coastline in coastlines:

    if coastline.geom_type == "LineString":
        lines = [coastline]
    else:
        lines = coastline.geoms

    for line in lines:

        coordinates = np.array(line.coords)

        longitude = np.radians(coordinates[:, 0])
        latitude = np.radians(coordinates[:, 1])

        # Convert latitude and longitude into 3D coordinates
        radius = earth_radius * 1.002

        x = radius * np.cos(latitude) * np.cos(longitude)
        y = radius * np.cos(latitude) * np.sin(longitude)
        z = radius * np.sin(latitude)

        ax.plot(
            x, y, z,
            color="#d0d0d0",
            linewidth=0.45,
            alpha=0.9
        )


# Draw latitude and longitude reference lines
for latitude_value in range(-60, 90, 30):

    longitude_values = np.linspace(-180, 180, 200)

    latitude_radians = np.radians(latitude_value)
    longitude_radians = np.radians(longitude_values)

    radius = earth_radius * 1.003

    x = radius * np.cos(latitude_radians) * np.cos(longitude_radians)
    y = radius * np.cos(latitude_radians) * np.sin(longitude_radians)
    z = radius * np.sin(latitude_radians) * np.ones(200)

    ax.plot(x, y, z, color="#6688aa", linewidth=0.35, alpha=0.45)


for longitude_value in range(-180, 180, 30):

    latitude_values = np.linspace(-90, 90, 200)

    latitude_radians = np.radians(latitude_values)
    longitude_radians = np.radians(longitude_value)

    radius = earth_radius * 1.003

    x = radius * np.cos(latitude_radians) * np.cos(longitude_radians)
    y = radius * np.cos(latitude_radians) * np.sin(longitude_radians)
    z = radius * np.sin(latitude_radians)

    ax.plot(x, y, z, color="#6688aa", linewidth=0.35, alpha=0.45)

# Draw first satellite orbit in red
ax.plot(
    first_orbit[0],
    first_orbit[1],
    first_orbit[2],
    color="#ff2020",
    linewidth=1.8,
    label=first_satellite.name
)

# Draw second satellite orbit in blue
ax.plot(
    second_orbit[0],
    second_orbit[1],
    second_orbit[2],
    color="#2563eb",
    linewidth=1.8,
    label=second_satellite.name
)

# Mark current satellite positions
ax.scatter(
    first_orbit[0][0],
    first_orbit[1][0],
    first_orbit[2][0],
    color="#ff2020",
    s=60
)

ax.scatter(
    second_orbit[0][0],
    second_orbit[1][0],
    second_orbit[2][0],
    color="#2563eb",
    s=60
)

# Label first satellite
ax.text(
    first_orbit[0][0],
    first_orbit[1][0],
    first_orbit[2][0],
    first_satellite.name,
    color="#ff2020",
    fontsize=9
)

# Label second satellite
ax.text(
    second_orbit[0][0],
    second_orbit[1][0],
    second_orbit[2][0],
    second_satellite.name,
    color="#2563eb",
    fontsize=9
)


# Display satellite altitude information
ax.text(
    first_orbit[0][0],
    first_orbit[1][0],
    first_orbit[2][0] - 500,
    f"Altitude: {first_data[3]:.1f} km",
    color="#ff6666",
    fontsize=8
)

ax.text(
    second_orbit[0][0],
    second_orbit[1][0],
    second_orbit[2][0] - 500,
    f"Altitude: {second_data[3]:.1f} km",
    color="#6699ff",
    fontsize=8
)

# Add legend
ax.legend()

# Add title
ax.set_title(
    "3D SATELLITE ORBITAL VIEW",
    color="red",
    fontsize=16
)

# Set axis labels
ax.set_xlabel("X (km)", color="white")
ax.set_ylabel("Y (km)", color="white")
ax.set_zlabel("Z (km)", color="white")

ax.tick_params(colors="white")

# Set equal axis proportions
ax.set_box_aspect([1, 1, 1])

# Adjust 3D viewing angle
ax.view_init(elev=25, azim=45)

# Automatically adjust the viewing area
max_distance = max(
    max(abs(value) for value in first_orbit[i] + second_orbit[i])
    for i in range(3)
)

view_limit = max(earth_radius * 1.5, max_distance * 1.1)

ax.set_xlim(-view_limit, view_limit)
ax.set_ylim(-view_limit, view_limit)
ax.set_zlim(-view_limit, view_limit)

# Improve 3D perspective
ax.set_proj_type("ortho")


# CALCULATE SATELLITE GROUND TRACKS

def get_ground_track(satellite, current_time):

    longitudes = []
    latitudes = []

    previous_longitude = None

    for minute in range(91):

        future_time = ts.tt_jd(
            current_time.tt + minute / 1440
        )

        geocentric = satellite.at(future_time)
        subpoint = geocentric.subpoint()

        longitude = subpoint.longitude.degrees
        latitude = subpoint.latitude.degrees

        # Prevent lines from crossing the entire map
        if previous_longitude is not None:
            if abs(longitude - previous_longitude) > 180:
                longitudes.append(np.nan)
                latitudes.append(np.nan)

        longitudes.append(longitude)
        latitudes.append(latitude)

        previous_longitude = longitude

    return longitudes, latitudes


# Calculate both ground tracks
first_track = get_ground_track(first_satellite, current_time)
second_track = get_ground_track(second_satellite, current_time)


# CREATE GROUND TRACK MAP

ground_fig = plt.figure(figsize=(12, 6), facecolor="#080808")

ground_ax = ground_fig.add_subplot(
    1, 1, 1,
    projection=ccrs.PlateCarree()
)

ground_ax.set_facecolor("#101820")
ground_ax.set_global()

# Draw continents and coastlines
ground_ax.coastlines(
    resolution="110m",
    color="#d0d0d0",
    linewidth=0.6
)

# Add latitude and longitude grid
ground_ax.gridlines(
    draw_labels=True,
    color="#6688aa",
    alpha=0.45,
    linestyle="--"
)

# Plot first satellite ground track
ground_ax.plot(
    first_track[0],
    first_track[1],
    color="#ff2020",
    linewidth=1.8,
    label=first_satellite.name,
    transform=ccrs.PlateCarree()
)

# Plot second satellite ground track
ground_ax.plot(
    second_track[0],
    second_track[1],
    color="#2563eb",
    linewidth=1.8,
    label=second_satellite.name,
    transform=ccrs.PlateCarree()
)

ground_ax.set_title(
    "SATELLITE GROUND TRACK COMPARISON",
    color="white",
    fontsize=16
)

ground_ax.legend(
    facecolor="#151515",
    labelcolor="white"
)

plt.tight_layout()
plt.show()
