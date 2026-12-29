import tkinter as tk
from tkinter import ttk
from enum import Enum


class Method(Enum):
    AVG_ALL = "Calculate average PSD across all channels"
    AVG_CORRESPONDING = "Average gain on corresponding channels"
    MANUAL = "Choose channels manually"


def gain_tab(notebook, import_file, run_gain_analysis):
    def update_channel_state(event=None):
        if method.get() == Method.MANUAL.value:
            signal1_channel_entry.config(state="normal")
            signal2_channel_entry.config(state="normal")
        else:
            signal1_channel_entry.config(state="disabled")
            signal2_channel_entry.config(state="disabled")

    def update_y_limit_state():
        if auto_y_limit.get():
            min_y_entry.config(state="disabled")
            max_y_entry.config(state="disabled")
        else:
            min_y_entry.config(state="normal")
            max_y_entry.config(state="normal")

    tab = ttk.Frame(notebook, padding=20)

    # ---------- Variables ----------
    signal1_path = tk.StringVar()
    signal2_path = tk.StringVar()

    signal1_channel = tk.StringVar()
    signal2_channel = tk.StringVar()

    method = tk.StringVar(
        value=Method.AVG_ALL.value
    )
    align = tk.BooleanVar(value=True)
    epsilon = tk.StringVar(value="1e-20")
    nperseg = tk.StringVar(value="4096")

    auto_y_limit = tk.BooleanVar(value=True)
    min_y = tk.StringVar()
    max_y = tk.StringVar()

    # ---------- Main layout ----------
    tab.columnconfigure(0, weight=1)

    ttk.Label(
        tab,
        text="Gain analysis",
        font=("Segoe UI", 16, "bold")
    ).grid(row=0, column=0, sticky="w")

    ttk.Label(
        tab,
        text="Calculates the gain between two multi-channel recordings.\n"
        "Two averaging methods are available:\n"
        "1. Calculate the average PSD across all channels for each recording, then calculate the gain.\n"
        "2. Calculate the gain for each pair of corresponding channels, then average the resulting gains.\n"
        "Or you can choose the channels for each audio file separately. The gain between 2 selected channels will be "
             "calculated.",
        font=("Segoe UI", 10)
    ).grid(row=1, column=0, sticky="w", pady=(0, 15))

    # ---------- Input files ----------
    files_frame = ttk.LabelFrame(
        tab,
        text="Input files",
        padding=12
    )
    files_frame.grid(row=2, column=0, sticky="ew", pady=(0, 12))

    files_frame.columnconfigure(1, weight=1)

    ttk.Label(
        files_frame,
        text="Signal 1:"
    ).grid(row=0, column=0, sticky="w", padx=(0, 10), pady=5)

    ttk.Entry(
        files_frame,
        textvariable=signal1_path,
    ).grid(row=0, column=1, sticky="ew", pady=5)

    ttk.Button(
        files_frame,
        text="Browse...",
        command=lambda: import_file(signal1_path)
    ).grid(row=0, column=2, padx=(10, 0), pady=5)

    ttk.Label(
        files_frame,
        text="Signal 2:"
    ).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=5)

    ttk.Entry(
        files_frame,
        textvariable=signal2_path,
    ).grid(row=1, column=1, sticky="ew", pady=5)

    ttk.Button(
        files_frame,
        text="Browse...",
        command=lambda: import_file(signal2_path)
    ).grid(row=1, column=2, padx=(10, 0), pady=5)

    # ---------- Analysis settings ----------
    settings_frame = ttk.LabelFrame(
        tab,
        text="Analysis settings",
        padding=12
    )
    settings_frame.grid(row=3, column=0, sticky="ew", pady=(0, 15))

    settings_frame.columnconfigure(1, weight=1)

    ttk.Label(
        settings_frame,
        text="Averaging method:"
    ).grid(row=0, column=0, sticky="w", padx=(0, 15), pady=7)

    method_select = ttk.Combobox(
        settings_frame,
        textvariable=method,
        values=[m.value for m in Method],
        state="readonly",
        width=45
    )
    method_select.grid(row=0, column=1, sticky="ew", pady=7)

    method_select.bind("<<ComboboxSelected>>", update_channel_state)

    ttk.Label(settings_frame, text="Averaging method does not matter when comparing mono files.").grid(row=1,
                                                                                                         column=0,
                                                                                                         sticky="w",
                                                                                                         padx=(0, 15),
                                                                                                         pady=7)

    ttk.Label(
        settings_frame,
        text="Signal 1 channel:"
    ).grid(row=2, column=0, sticky="w", padx=(0, 15), pady=7)

    signal1_channel_entry = ttk.Entry(
        settings_frame,
        textvariable=signal1_channel,
        width=18,
        state="disabled"
    )

    signal1_channel_entry.grid(row=2, column=1, sticky="w", pady=7)

    ttk.Label(
        settings_frame,
        text="Signal 2 channel:"
    ).grid(row=3, column=0, sticky="w", padx=(0, 15), pady=7)

    signal2_channel_entry = ttk.Entry(
        settings_frame,
        textvariable=signal2_channel,
        width=18,
        state="disabled"
    )

    signal2_channel_entry.grid(row=3, column=1, sticky="w", pady=7)

    ttk.Checkbutton(
        settings_frame,
        text="Align signals using cross-correlation",
        variable=align
    ).grid(
        row=4, column=0, columnspan=2,
        sticky="w", pady=7
    )

    ttk.Label(
        settings_frame,
        text="Epsilon:"
    ).grid(row=5, column=0, sticky="w", padx=(0, 15), pady=7)

    ttk.Entry(
        settings_frame,
        textvariable=epsilon,
        width=18
    ).grid(row=5, column=1, sticky="w", pady=7)

    ttk.Label(
        settings_frame,
        text="Welch segment length (nperseg):"
    ).grid(row=6, column=0, sticky="w", padx=(0, 15), pady=7)

    ttk.Entry(
        settings_frame,
        textvariable=nperseg,
        width=18
    ).grid(row=6, column=1, sticky="w", pady=7)

    # ---------- Graph settings ----------
    settings_frame = ttk.LabelFrame(
        tab,
        text="Graph settings",
        padding=12
    )
    settings_frame.grid(row=4, column=0, sticky="ew", pady=(0, 15))

    settings_frame.columnconfigure(1, weight=1)

    ttk.Checkbutton(
        settings_frame,
        text="Auto Y limit",
        variable=auto_y_limit,
        command=lambda: update_y_limit_state()
    ).grid(row=0, column=0, columnspan=2, sticky="w", pady=7)

    ttk.Label(
        settings_frame,
        text="Min Y:"
    ).grid(row=1, column=0, sticky="w", padx=(0, 15), pady=7)

    min_y_entry = ttk.Entry(
        settings_frame,
        textvariable=min_y,
        width=18,
        state="disabled"
    )

    min_y_entry.grid(row=1, column=1, sticky="w", pady=7)

    ttk.Label(
        settings_frame,
        text="Max Y:"
    ).grid(row=2, column=0, sticky="w", padx=(0, 15), pady=7)

    max_y_entry = ttk.Entry(
        settings_frame,
        textvariable=max_y,
        width=18,
        state="disabled"
    )

    max_y_entry.grid(row=2, column=1, sticky="w", pady=7)

    # ---------- Analyze button ----------
    ttk.Button(
        tab,
        text="Analyze",
        command=lambda: run_gain_analysis(
            signal1_path,
            signal2_path,
            signal1_channel,
            signal2_channel,
            method,
            align,
            epsilon,
            nperseg,
            auto_y_limit,
            min_y,
            max_y
        )
    ).grid(row=5, column=0, sticky="e", pady=(5, 0))

    return tab
