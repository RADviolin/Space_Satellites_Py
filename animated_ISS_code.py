
from skyfield.api import load
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Download ISS orbital data
url = "https://celestrak.org/NORAD/elements/gp.php?GROUP=stations&FORMAT=tle"
satellites = load.tle_file(url)

iss = next(sat for sat in satellites if sat.name == "ISS (ZARYA)")

# Set up time
ts = load.timescale()
start_time = ts.now()

# Calculate future ISS positions
latitudes = []
longitudes = []

for minute in range(181):
    t = ts.tt_jd(start_time.tt + minute / 1440)
    geocentric = iss.at(t)
    subpoint = geocentric.subpoint()

    latitudes.append(subpoint.latitude.degrees)
    longitudes.append(subpoint.longitude.degrees)

# Create map
fig, ax = plt.subplots(figsize=(12, 6))

ax.set_xlim(-180, 180)
ax.set_ylim(-90, 90)
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.set_title("ISS Animated Ground Track")

ax.grid(True)

# Satellite marker and ground track
satellite_dot, = ax.plot([], [], "ro", markersize=8)
ground_track, = ax.plot([], [], "b-", linewidth=1)

# Animation update function
def update(frame):
    satellite_dot.set_data(
        [longitudes[frame]],
        [latitudes[frame]]
    )

    ground_track.set_data(
        longitudes[:frame + 1],
        latitudes[:frame + 1]
    )

    return satellite_dot, ground_track

# Create animation
animation = FuncAnimation(
    fig,
    update,
    frames=len(latitudes),
    interval=50,
    blit=True
)

plt.show()
