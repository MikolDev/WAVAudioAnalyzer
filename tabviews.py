import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import gain
import psd


def import_file(file_path_var):
    file_path = filedialog.askopenfilename(title="Select WAV file",
                                           filetypes=[("WAV files", "*.wav"), ("All files", "*.*")])
    if file_path:
        file_path_var.set(file_path)
    else:
        raise FileNotFoundError("File not found")


def run_gain_analysis(signal1_path, signal2_path, method, align, epsilon, nperseg):
    path1 = signal1_path.get()
    path2 = signal2_path.get()

    if not path1 or not path2:
        messagebox.showerror(
            "Error",
            "Please select both WAV files."
        )
        return

    try:
        epsilon_value = float(epsilon.get())
        nperseg_value = int(nperseg.get())

        if epsilon_value <= 0:
            raise ValueError("Epsilon must be greater than zero.")

        if nperseg_value < 2:
            raise ValueError("Nperseg must be at least 2.")

        gain.get_gain(
            path1,
            path2,
            align=align.get(),
            method=method.get(),
            epsilon=epsilon_value,
            nperseg=nperseg_value
        )

    except Exception as e:
        messagebox.showerror("Analysis error", str(e))


def run_psd_analysis(signal_path, epsilon, nperseg):
    path = signal_path.get()

    if not path:
        messagebox.showerror(
            "Error",
            "Please select WAV file."
        )
        return

    try:
        epsilon_value = float(epsilon.get())
        nperseg_value = int(nperseg.get())

        if epsilon_value <= 0:
            raise ValueError("Epsilon must be greater than zero.")

        if nperseg_value < 2:
            raise ValueError("Nperseg must be at least 2.")

        psd.get_psd(path, epsilon_value, nperseg_value)

    except Exception as e:
        messagebox.showerror("Analysis error", str(e))


def get_gain_tab(notebook):
    tab = ttk.Frame(notebook, padding=20)

    # ---------- Variables ----------
    signal1_path = tk.StringVar()
    signal2_path = tk.StringVar()

    method = tk.StringVar(
        value="Gain based on average PSD from all channels"
    )
    align = tk.BooleanVar(value=True)
    epsilon = tk.StringVar(value="1e-20")
    nperseg = tk.StringVar(value="4096")

    # ---------- Main layout ----------
    tab.columnconfigure(0, weight=1)

    ttk.Label(
        tab,
        text="Gain analysis",
        font=("Segoe UI", 16, "bold")
    ).grid(row=0, column=0, sticky="w", pady=(0, 15))

    # ---------- Input files ----------
    files_frame = ttk.LabelFrame(
        tab,
        text="Input files",
        padding=12
    )
    files_frame.grid(row=1, column=0, sticky="ew", pady=(0, 12))

    files_frame.columnconfigure(1, weight=1)

    ttk.Label(
        files_frame,
        text="Signal 1:"
    ).grid(row=0, column=0, sticky="w", padx=(0, 10), pady=5)

    ttk.Entry(
        files_frame,
        textvariable=signal1_path,
        state="readonly"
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
        state="readonly"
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
    settings_frame.grid(row=2, column=0, sticky="ew", pady=(0, 15))

    settings_frame.columnconfigure(1, weight=1)

    ttk.Label(
        settings_frame,
        text="Gain calculation method:"
    ).grid(row=0, column=0, sticky="w", padx=(0, 15), pady=7)

    method_select = ttk.Combobox(
        settings_frame,
        textvariable=method,
        values=[
            "Gain based on average PSD from all channels",
            "Average gain on corresponding channels"
        ],
        state="readonly",
        width=45
    )
    method_select.grid(row=0, column=1, sticky="ew", pady=7)

    ttk.Label(settings_frame, text="Calculation method does not matter when comparing mono files.").grid(row=1,
                                                                                                         column=0,
                                                                                                         sticky="w",
                                                                                                         padx=(0, 15),
                                                                                                         pady=7)

    ttk.Checkbutton(
        settings_frame,
        text="Align signals using cross-correlation",
        variable=align
    ).grid(
        row=2, column=0, columnspan=2,
        sticky="w", pady=7
    )

    ttk.Label(
        settings_frame,
        text="Epsilon:"
    ).grid(row=3, column=0, sticky="w", padx=(0, 15), pady=7)

    ttk.Entry(
        settings_frame,
        textvariable=epsilon,
        width=18
    ).grid(row=3, column=1, sticky="w", pady=7)

    ttk.Label(
        settings_frame,
        text="Welch segment length (nperseg):"
    ).grid(row=4, column=0, sticky="w", padx=(0, 15), pady=7)

    ttk.Entry(
        settings_frame,
        textvariable=nperseg,
        width=18
    ).grid(row=5, column=1, sticky="w", pady=7)

    # ---------- Analyze button ----------
    ttk.Button(
        tab,
        text="Analyze",
        command=lambda: run_gain_analysis(
            signal1_path,
            signal2_path,
            method,
            align,
            epsilon,
            nperseg
        )
    ).grid(row=3, column=0, sticky="e", pady=(5, 0))

    return tab


def get_psd_tab(notebook):
    tab = ttk.Frame(notebook, padding=20)

    # ---------- Variables ----------
    signal_path = tk.StringVar()
    epsilon = tk.StringVar(value="1e-20")
    nperseg = tk.StringVar(value="4096")

    # ---------- Main layout ----------
    tab.columnconfigure(0, weight=1)

    ttk.Label(
        tab,
        text="PSD analysis",
        font=("Segoe UI", 16, "bold")
    ).grid(row=0, column=0, sticky="w", pady=(0, 15))

    # ---------- Input files ----------
    files_frame = ttk.LabelFrame(
        tab,
        text="Input files",
        padding=12
    )
    files_frame.grid(row=1, column=0, sticky="ew", pady=(0, 12))

    files_frame.columnconfigure(1, weight=1)

    ttk.Label(
        files_frame,
        text="Signal:"
    ).grid(row=0, column=0, sticky="w", padx=(0, 10), pady=5)

    ttk.Entry(
        files_frame,
        textvariable=signal_path,
        state="readonly"
    ).grid(row=0, column=1, sticky="ew", pady=5)

    ttk.Button(
        files_frame,
        text="Browse...",
        command=lambda: import_file(signal_path)
    ).grid(row=0, column=2, padx=(10, 0), pady=5)

    # ---------- Analysis settings ----------
    settings_frame = ttk.LabelFrame(
        tab,
        text="Analysis settings",
        padding=12
    )
    settings_frame.grid(row=2, column=0, sticky="ew", pady=(0, 15))

    settings_frame.columnconfigure(1, weight=1)

    ttk.Label(
        settings_frame,
        text="Epsilon:"
    ).grid(row=3, column=0, sticky="w", padx=(0, 15), pady=7)

    ttk.Entry(
        settings_frame,
        textvariable=epsilon,
        width=18
    ).grid(row=3, column=1, sticky="w", pady=7)

    ttk.Label(
        settings_frame,
        text="Welch segment length (nperseg):"
    ).grid(row=4, column=0, sticky="w", padx=(0, 15), pady=7)

    ttk.Entry(
        settings_frame,
        textvariable=nperseg,
        width=18
    ).grid(row=5, column=1, sticky="w", pady=7)

    # ---------- Analyze button ----------
    ttk.Button(
        tab,
        text="Analyze",
        command=lambda: run_psd_analysis(
            signal_path,
            epsilon,
            nperseg
        )
    ).grid(row=3, column=0, sticky="e", pady=(5, 0))

    return tab

