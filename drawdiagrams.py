import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from scipy.ndimage import uniform_filter1d
import numpy as np


def draw_gain_graph(signal, f, limit_f, plot_label, x_label, y_label, title, min_y, max_y):
    mask = f <= limit_f

    f_plot = f[mask]
    signal_plot = signal[mask]

    plt.figure(figsize=(12, 5))

    window_size = 5

    signal_smooth = np.convolve(
        signal_plot,
        np.ones(window_size) / window_size,
        mode="same"
    )

    plt.plot(
        f_plot,
        signal_plot,
        color="lightblue",
        alpha=0.6,
        linewidth=1,
        label="Pure data"
    )

    plt.plot(
        f_plot,
        signal_smooth,
        color="blue",
        linewidth=1.5,
        label=plot_label
    )

    plt.axhline(0, color="gray", linestyle="--")

    if min_y is not None and max_y is not None:
        plt.ylim(min_y, max_y)

    ax = plt.gca()
    ax.xaxis.set_major_locator(MultipleLocator(500))

    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)

    plt.grid(True, which="both", ls="-", alpha=0.2)
    plt.legend()

    plt.tight_layout()

    plt.show()


def draw_psd_graph(signal, f, limit_f, plot_label, x_label, y_label, title, min_y, max_y):
    mask = f <= limit_f

    f_plot = f[mask]
    signal_plot = signal[mask]

    plt.figure(figsize=(12, 5))

    window_size = 5

    signal_smooth = uniform_filter1d(
        signal_plot,
        size=window_size,
        mode="nearest"
    )

    plt.plot(
        f_plot,
        signal_plot,
        color="lightblue",
        alpha=0.6,
        linewidth=1,
        label="Pure data"
    )

    plt.plot(
        f_plot,
        signal_smooth,
        color="blue",
        linewidth=1.5,
        label=plot_label
    )

    if min_y is not None and max_y is not None:
        plt.ylim(min_y, max_y)

    ax = plt.gca()
    ax.xaxis.set_major_locator(MultipleLocator(500))

    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)

    plt.grid(True, which="both", ls="-", alpha=0.2)
    plt.legend()

    plt.tight_layout()

    plt.show()


def draw_psd_multi_graph(signal1, signal2, f, limit_f, x_label, y_label, title, min_y, max_y):
    mask = f <= limit_f

    f_plot = f[mask]
    signal1_plot = signal1[mask]
    signal2_plot = signal2[mask]

    plt.figure(figsize=(12, 5))

    window_size = 5

    signal1_smooth = uniform_filter1d(
        signal1_plot,
        size=window_size,
        mode="nearest"
    )

    signal2_smooth = uniform_filter1d(
        signal2_plot,
        size=window_size,
        mode="nearest"
    )

    plt.plot(
        f_plot,
        signal1_plot,
        color="lightblue",
        alpha=0.6,
        linewidth=1,
        label="Pure data 1"
    )

    plt.plot(
        f_plot,
        signal2_plot,
        color="lightblue",
        alpha=0.6,
        linewidth=1,
        label="Pure data 2"
    )

    plt.plot(
        f_plot,
        signal1_smooth,
        color="blue",
        linewidth=1.5,
        label="PSD 1 smoothed"
    )

    plt.plot(
        f_plot,
        signal2_smooth,
        color="red",
        linewidth=1.5,
        label="PSD 2 smoothed"
    )

    if min_y is not None and max_y is not None:
        plt.ylim(min_y, max_y)

    ax = plt.gca()
    ax.xaxis.set_major_locator(MultipleLocator(500))

    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)

    plt.grid(True, which="both", ls="-", alpha=0.2)
    plt.legend()

    plt.tight_layout()

    plt.show()


def draw_psd_channels_graph(signals, f, limit_f, x_label, y_label, title, min_y, max_y):
    mask = f <= limit_f

    f_plot = f[mask]

    plt.figure(figsize=(12, 5))

    window_size = 5

    channel_number = 1

    for signal in signals:
        signal_plot = signal[mask]

        signal_smooth = uniform_filter1d(
            signal_plot,
            size=window_size,
            mode="nearest"
        )

        plt.plot(
            f_plot,
            signal_smooth,
            linewidth=1,
            label=f"Channel {channel_number}"
        )

        channel_number += 1

    if min_y is not None and max_y is not None:
        plt.ylim(min_y, max_y)

    ax = plt.gca()
    ax.xaxis.set_major_locator(MultipleLocator(500))

    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)

    plt.grid(True, which="both", ls="-", alpha=0.2)
    plt.legend()

    plt.tight_layout()

    plt.show()
