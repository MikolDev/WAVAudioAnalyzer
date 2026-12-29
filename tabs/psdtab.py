import tkinter as tk
from tkinter import ttk


def psd_tab(notebook, import_file, run_psd_analysis):
    def update_signal1_channel_state():
        if consider_all_channels1.get():
            signal1_channel_entry.config(state="disabled")
        else:
            signal1_channel_entry.config(state="normal")

    def update_signal2_channel_state():
        if consider_all_channels2.get():
            signal2_channel_entry.config(state="disabled")
        else:
            signal2_channel_entry.config(state="normal")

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

    consider_all_channels1 = tk.BooleanVar(value=True)
    consider_all_channels2 = tk.BooleanVar(value=True)
    signal1_channel = tk.StringVar()
    signal2_channel = tk.StringVar()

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
        text="Average PSD analysis",
        font=("Segoe UI", 16, "bold")
    ).grid(row=0, column=0, sticky="w")

    ttk.Label(
        tab,
        text="Calculates and displays the Power Spectral Density (PSD) of a recording.\n"
             "The second recording is optional.\n"
             "If only one recording is provided, its average PSD across all channels is displayed.\n"
             "If two recordings are provided, their average PSDs are calculated and displayed for comparison.",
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

    # ---------- Settings columns ----------
    settings_container = ttk.Frame(tab)
    settings_container.grid(row=3, column=0, sticky="ew", pady=(0, 10))

    settings_container.columnconfigure(0, weight=1)
    settings_container.columnconfigure(1, weight=1)

    # ---------- Analysis settings ----------
    settings_frame = ttk.LabelFrame(
        settings_container,
        text="Analysis settings",
        padding=10
    )
    settings_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

    settings_frame.columnconfigure(1, weight=1)

    # Signal 1 channel selection
    ttk.Checkbutton(
        settings_frame,
        text="Consider all channels in signal 1",
        variable=consider_all_channels1,
        command=update_signal1_channel_state
    ).grid(
        row=0, column=0, columnspan=2,
        sticky="w", pady=5
    )

    ttk.Label(
        settings_frame,
        text="Signal 1 channel:"
    ).grid(row=1, column=0, sticky="w", padx=(0, 8), pady=5)

    signal1_channel_entry = ttk.Entry(
        settings_frame,
        textvariable=signal1_channel,
        width=12,
        state="disabled"
    )
    signal1_channel_entry.grid(row=1, column=1, sticky="w", pady=5)

    # Signal 2 channel selection
    ttk.Checkbutton(
        settings_frame,
        text="Consider all channels in signal 2",
        variable=consider_all_channels2,
        command=update_signal2_channel_state
    ).grid(
        row=2, column=0, columnspan=2,
        sticky="w", pady=5
    )

    ttk.Label(
        settings_frame,
        text="Signal 2 channel:"
    ).grid(row=3, column=0, sticky="w", padx=(0, 8), pady=5)

    signal2_channel_entry = ttk.Entry(
        settings_frame,
        textvariable=signal2_channel,
        width=12,
        state="disabled"
    )
    signal2_channel_entry.grid(row=3, column=1, sticky="w", pady=5)

    # Align signals
    ttk.Checkbutton(
        settings_frame,
        text="Align signals using cross-correlation",
        variable=align
    ).grid(
        row=4, column=0, columnspan=2,
        sticky="w", pady=5
    )

    # Epsilon
    ttk.Label(
        settings_frame,
        text="Epsilon:"
    ).grid(row=5, column=0, sticky="w", padx=(0, 8), pady=5)

    ttk.Entry(
        settings_frame,
        textvariable=epsilon,
        width=12
    ).grid(row=5, column=1, sticky="w", pady=5)

    # Welch segment length
    ttk.Label(
        settings_frame,
        text="Welch segment length (nperseg):"
    ).grid(row=6, column=0, sticky="w", padx=(0, 8), pady=5)

    ttk.Entry(
        settings_frame,
        textvariable=nperseg,
        width=12
    ).grid(row=6, column=1, sticky="w", pady=5)

    # ---------- Graph settings ----------
    graph_frame = ttk.LabelFrame(
        settings_container,
        text="Graph settings",
        padding=10
    )
    graph_frame.grid(row=0, column=1, sticky="nsew", padx=(6, 0))

    graph_frame.columnconfigure(1, weight=1)

    ttk.Checkbutton(
        graph_frame,
        text="Auto Y limit",
        variable=auto_y_limit,
        command=update_y_limit_state
    ).grid(
        row=0, column=0, columnspan=2,
        sticky="w", pady=5
    )

    ttk.Label(
        graph_frame,
        text="Min Y:"
    ).grid(row=1, column=0, sticky="w", padx=(0, 8), pady=5)

    min_y_entry = ttk.Entry(
        graph_frame,
        textvariable=min_y,
        width=12,
        state="disabled"
    )
    min_y_entry.grid(row=1, column=1, sticky="w", pady=5)

    ttk.Label(
        graph_frame,
        text="Max Y:"
    ).grid(row=2, column=0, sticky="w", padx=(0, 8), pady=5)

    max_y_entry = ttk.Entry(
        graph_frame,
        textvariable=max_y,
        width=12,
        state="disabled"
    )
    max_y_entry.grid(row=2, column=1, sticky="w", pady=5)

    # ---------- Analyze button ----------
    ttk.Button(
        tab,
        text="Analyze",
        command=lambda: run_psd_analysis(
            signal1_path,
            signal2_path,
            signal1_channel,
            signal2_channel,
            consider_all_channels1,
            consider_all_channels2,
            align,
            epsilon,
            nperseg,
            auto_y_limit,
            min_y,
            max_y
        )
    ).grid(row=4, column=0, sticky="e", pady=(5, 0))

    return tab


def psd_tab_channels(notebook, import_file, run_psd_channels_analysis):
    def update_y_limit_state():
        if auto_y_limit.get():
            min_y_entry.config(state="disabled")
            max_y_entry.config(state="disabled")
        else:
            min_y_entry.config(state="normal")
            max_y_entry.config(state="normal")

    tab = ttk.Frame(notebook, padding=20)

    # ---------- Variables ----------
    signal_path = tk.StringVar()
    epsilon = tk.StringVar(value="1e-20")
    nperseg = tk.StringVar(value="4096")

    auto_y_limit = tk.BooleanVar(value=True)
    min_y = tk.StringVar()
    max_y = tk.StringVar()

    # ---------- Main layout ----------
    tab.columnconfigure(0, weight=1)

    ttk.Label(
        tab,
        text="PSD channels analysis",
        font=("Segoe UI", 16, "bold")
    ).grid(row=0, column=0, sticky="w")

    ttk.Label(
        tab,
        text="Calculates and displays the Power Spectral Density (PSD) of a recording.\n"
             "If a recording has multiple channels, it will draw a graph for each.",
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
        text="Signal:"
    ).grid(row=0, column=0, sticky="w", padx=(0, 10), pady=5)

    ttk.Entry(
        files_frame,
        textvariable=signal_path,
    ).grid(row=0, column=1, sticky="ew", pady=5)

    ttk.Button(
        files_frame,
        text="Browse...",
        command=lambda: import_file(signal_path)
    ).grid(row=0, column=2, padx=(10, 0), pady=5)

    # ---------- Settings columns ----------
    settings_container = ttk.Frame(tab)
    settings_container.grid(row=3, column=0, sticky="ew", pady=(0, 10))

    settings_container.columnconfigure(0, weight=1)
    settings_container.columnconfigure(1, weight=1)

    # ---------- Analysis settings ----------
    settings_frame = ttk.LabelFrame(
        settings_container,
        text="Analysis settings",
        padding=10
    )
    settings_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

    settings_frame.columnconfigure(1, weight=1)

    ttk.Label(
        settings_frame,
        text="Epsilon:"
    ).grid(row=0, column=0, sticky="w", padx=(0, 8), pady=5)

    ttk.Entry(
        settings_frame,
        textvariable=epsilon,
        width=12
    ).grid(row=0, column=1, sticky="w", pady=5)

    ttk.Label(
        settings_frame,
        text="Welch segment length (nperseg):"
    ).grid(row=1, column=0, sticky="w", padx=(0, 8), pady=5)

    ttk.Entry(
        settings_frame,
        textvariable=nperseg,
        width=12
    ).grid(row=1, column=1, sticky="w", pady=5)

    # ---------- Graph settings ----------
    graph_frame = ttk.LabelFrame(
        settings_container,
        text="Graph settings",
        padding=10
    )
    graph_frame.grid(row=0, column=1, sticky="nsew", padx=(6, 0))

    graph_frame.columnconfigure(1, weight=1)

    ttk.Checkbutton(
        graph_frame,
        text="Auto Y limit",
        variable=auto_y_limit,
        command=update_y_limit_state
    ).grid(
        row=0, column=0, columnspan=2,
        sticky="w", pady=5
    )

    ttk.Label(
        graph_frame,
        text="Min Y:"
    ).grid(row=1, column=0, sticky="w", padx=(0, 8), pady=5)

    min_y_entry = ttk.Entry(
        graph_frame,
        textvariable=min_y,
        width=12,
        state="disabled"
    )
    min_y_entry.grid(row=1, column=1, sticky="w", pady=5)

    ttk.Label(
        graph_frame,
        text="Max Y:"
    ).grid(row=2, column=0, sticky="w", padx=(0, 8), pady=5)

    max_y_entry = ttk.Entry(
        graph_frame,
        textvariable=max_y,
        width=12,
        state="disabled"
    )
    max_y_entry.grid(row=2, column=1, sticky="w", pady=5)

    # ---------- Analyze button ----------
    ttk.Button(
        tab,
        text="Analyze",
        command=lambda: run_psd_channels_analysis(
            signal_path,
            epsilon,
            nperseg,
            auto_y_limit,
            min_y,
            max_y
        )
    ).grid(row=4, column=0, sticky="e", pady=(5, 0))

    return tab
