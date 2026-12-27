# Radar Pulse & Range Simulator (Python)

A lightweight **X-band pulsed radar simulator** built in Python. It models Time-of-Flight (ToF) range calculation, maximum unambiguous range, Doppler shift for moving targets, Gaussian thermal noise, and matched-filter echo detection.

## Core Physics
* **Range Equation:** $R = \frac{c \cdot \Delta t}{2}$
* **Maximum Unambiguous Range:** $R_{max} = \frac{c}{2 \cdot \text{PRF}}$
* **Doppler Shift:** $f_d = \frac{2v}{\lambda}$

## Sample Output
![Radar Simulation Plot](output/radar_simulation.png)

## Quick Start
```bash
git clone [https://github.com/Shanthanu-legit/radar-pulse-sim.git](https://github.com/Shanthanu-legit/radar-pulse-sim.git)
cd radar-pulse-sim
pip install -r requirements.txt
python3 radar_sim.py