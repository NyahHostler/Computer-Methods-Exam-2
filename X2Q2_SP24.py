import math
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt


def circuit_odes(time, state, *params):
    """Defines the differential equations for the circuit."""
    source_func, L, R, C = params

    current_1, current_2 = state
    voltage_in = source_func(time)

    dI1_dt = (voltage_in - R * (current_1 - current_2)) / L
    dI2_dt = (R * (current_1 - current_2)) / C

    return [dI1_dt, dI2_dt]


def run_simulation(L=20, R=10, C=0.05, A=20, freq=20, phase=0, duration=10, points=500):
    """Runs the time-domain simulation."""
    omega = 2 * math.pi * freq
    phase_rad = math.radians(phase)

    input_voltage = lambda t: A * math.sin(omega * t + phase_rad)

    initial_conditions = [0.0, 0.0]
    time_values = np.linspace(0, duration, int(points))

    solution = solve_ivp(
        circuit_odes,
        (0, duration),
        initial_conditions,
        t_eval=time_values,
        args=(input_voltage, L, R, C)
    )

    return solution


def plot_results(*args, axis=None):
    """Plots currents and capacitor voltage."""
    if axis is None:
        axis = plt.subplot()
        show_plot = True
    else:
        show_plot = False

    R, time_vals, sol = args[0]

    # currents
    axis.plot(time_vals, sol.y[0], label="i₁")
    axis.plot(time_vals, sol.y[1], label="i₂")
    axis.set_xlabel("Time")
    axis.set_ylabel("Current")
    axis.legend()

    # voltage on secondary axis
    ax_v = axis.twinx()
    vc = R * (sol.y[1] - sol.y[0])
    ax_v.plot(time_vals, vc, linestyle="--", label="V_c")
    ax_v.set_ylabel("Voltage")

    if show_plot:
        plt.show()