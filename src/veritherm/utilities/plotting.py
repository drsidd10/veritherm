"""
plotting.py

Standard plotting utilities.

Repository Philosophy
---------------------

Plots should support engineering
understanding rather than decoration.
"""

import matplotlib.pyplot as plt


def plot_temperature_profile(
    position,
    temperature,
    title="Temperature Profile",
):
    """
    Plot temperature distribution.
    """

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.plot(
        position,
        temperature,
        linewidth=2,
    )

    ax.set_xlabel(
        "Position [m]"
    )

    ax.set_ylabel(
        "Temperature [°C]"
    )

    ax.set_title(title)

    ax.grid(True)

    return fig, ax


def plot_convergence_history(
    mesh_sizes,
    errors,
    title="Convergence Study",
):
    """
    Plot error versus mesh size.
    """

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.loglog(
        mesh_sizes,
        errors,
        marker="o",
    )

    ax.set_xlabel(
        "Number of Nodes"
    )

    ax.set_ylabel(
        "L2 Error"
    )

    ax.set_title(title)

    ax.grid(True)

    return fig, ax


def plot_transient_response(
    time,
    temperature,
    title="Transient Response",
):
    """
    Plot transient response.
    """

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.plot(
        time,
        temperature,
        linewidth=2,
    )

    ax.set_xlabel(
        "Time [s]"
    )

    ax.set_ylabel(
        "Temperature [°C]"
    )

    ax.set_title(title)

    ax.grid(True)

    return fig, ax