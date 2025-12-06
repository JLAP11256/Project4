import numpy as np
import matplotlib.pyplot as plt
from fitting_functions import mB_to_Pa, kt_to_metric


data = np.loadtxt("hurricanef.csv", delimiter=",", dtype=str, skiprows=1)


pressures_mB = [float(x) for x in data[:, 1]]
winds_kt = [float(x) for x in data[:, 2]]
labels = data[:, 3]


assert mB_to_Pa(5) == 500
assert round(kt_to_metric(150)) == 77


pressures_Pa = [mB_to_Pa(x) for x in pressures_mB]
winds_ms = [kt_to_metric(x) for x in winds_kt]

N = len(pressures_mB)
hours = np.linspace(0, (N-1)*6, N)
print("Hours =", hours)

color_map = {
    "TD": "cyan",
    "TS": "blue",
    "H1": "green",
    "H2": "orange",
    "H3": "red",
    "H4": "purple",
    "H5": "black"
}
colors = [color_map.get(lbl, "gray") for lbl in labels]
plt.figure()
plt.scatter(hours, winds_ms, c=colors)
plt.plot(hours, winds_ms, alpha=0.5)
plt.xlabel("Time (hours)")
plt.ylabel("Wind Speed (m/s)")
plt.title("Hurricane Wind Speed vs. Time")
plt.grid(True)
plt.show()

plt.figure()
plt.scatter(hours, pressures_Pa, c=colors)
plt.plot(hours, pressures_Pa, alpha=0.5)
plt.xlabel("Time (hours)")
plt.ylabel("Pressure (Pa)")
plt.title("Hurricane Pressure vs. Time")
plt.grid(True)
plt.show()
