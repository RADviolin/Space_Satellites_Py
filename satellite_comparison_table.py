from skyfield.api import load
import matplotlib.pyplot as plt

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

plt.show()
