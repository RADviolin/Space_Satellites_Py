

# Space_Satellites_Py

On February 10, 2009, Iridium 33 and Kosmos 2251, two satellites collided above Siberia, leading to the generation of thousands of trackable debris fragments and their destruction. This event emphasized the need to predict close approaches and track the orbits of satellites.


This is my final project for a Python class. I developed this to combine my interests in Remote Sensing from Science Olympiad with programming.

## What I did

- Added satellites to a 2D diagram of Earth and model their orbital path, adjust speeds and locations, and show their positions.
- Used Matplotlib to graph and NumPy to perform calculations.
- Used Skyfield to determine orbit calculations and CelesTrak for orbit data.
- I want to look at objects that pass within a chosen distance threshold.
- Successfully resulted in a working two-satellite simulation with tracking and monitoring, and alerts when in close proximity.
- Additionally, I would like to evaluate/display historic close approaches.

Very first step:
<img width="782" height="680" alt="image" src="https://github.com/user-attachments/assets/08514e81-8301-4cf2-8cc2-f7c66f7a00c1" />



## Math 
For simplicity, I'm considering the satellite to be a circle and using example values: orbital radius = 6500 km
angle = 97

and basic trig concepts: 
x = r cos(theta)



y = r sin(theta)


- r = distance from Earth's center
- theta = satellite's angle around Earth
- x and y = satellite's position

Fictional satellites are named "SKZ" and "jiniret" for my first sim.

Image is of my first visualization, 2D Earth, using NumPy and MatPlotLib

## How it works

- **Circular orbit model:** a satellite moves at `v = sqrt(μ / r)` (r=radius), so lower orbits are faster. SKZ (3,629 km altitude) takes 166 minutes per orbit and Jiniret (2,129 km) takes 130.
- **Real satellites:** orbit data (TLEs) from CelesTrak, propagated with Skyfield.
- **Earth-fixed view:** the 3D orbits and the ground tracks use a frame that rotates with Earth, so they line up with the coastlines.

## What I learned:
- After initially programming this, and working to make it "work" was challenging but gave me confidence in programming. Lots of debugging happened.
  
## Limitations and next steps: 
2D, circular orbits, fictional satellites, no perturbations

Here is a screenshot of satellite MMS4 tracking using Skyfield.
<img width="1850" height="961" alt="image" src="https://github.com/user-attachments/assets/53682919-6ad3-4556-8273-be627cf78ae9" />



