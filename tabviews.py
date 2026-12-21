from tkinter import filedialog, ttk, messagebox
import gain
import psd
from tabs import gaintab, psdtab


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


def run_psd_analysis(signal1_path, signal2_path, align, epsilon, nperseg):
    path1 = signal1_path.get()
    path2 = signal2_path.get()

    if not path1:
        messagebox.showerror(
            "Error",
            "Please select at least one WAV file."
        )
        return

    try:
        epsilon_value = float(epsilon.get())
        nperseg_value = int(nperseg.get())

        if epsilon_value <= 0:
            raise ValueError("Epsilon must be greater than zero.")

        if nperseg_value < 2:
            raise ValueError("Nperseg must be at least 2.")

        if not path2:
            psd.get_psd(path1, epsilon_value, nperseg_value)
        else:
            psd.get_multi_psd(path1, path2, align, epsilon_value, nperseg_value)

    except Exception as e:
        messagebox.showerror("Analysis error", str(e))


def run_psd_channels_analysis(signal_path, epsilon, nperseg):
    path = signal_path.get()

    if not path:
        messagebox.showerror(
            "Error",
            "Please select a WAV file."
        )
        return

    try:
        epsilon_value = float(epsilon.get())
        nperseg_value = int(nperseg.get())

        if epsilon_value <= 0:
            raise ValueError("Epsilon must be greater than zero.")

        if nperseg_value < 2:
            raise ValueError("Nperseg must be at least 2.")

        psd.get_psd_channels(path, epsilon_value, nperseg_value)

    except Exception as e:
        messagebox.showerror("Analysis error", str(e))


def get_gain_tab(notebook):
    return gaintab.gain_tab(notebook, import_file, run_gain_analysis)


def get_psd_tab(notebook):
    return psdtab.psd_tab(notebook, import_file, run_psd_analysis)


def get_psd_channels_tab(notebook):
    return psdtab.psd_tab_channels(notebook, import_file, run_psd_channels_analysis)