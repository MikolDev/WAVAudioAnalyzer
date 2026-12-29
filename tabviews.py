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


def run_gain_analysis(
        signal1_path,
        signal2_path,
        channel1,
        channel2,
        method,
        align,
        epsilon,
        nperseg,
        auto_y_limit,
        min_y,
        max_y
):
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
        method_value = method.get()

        if epsilon_value <= 0:
            raise ValueError("Epsilon must be greater than zero.")

        if nperseg_value < 2:
            raise ValueError("Nperseg must be at least 2.")

        if auto_y_limit.get():
            min_y = None
            max_y = None
        else:
            try:
                min_y = float(min_y.get())
                max_y = float(max_y.get())
            except ValueError:
                raise ValueError("Y limits must be numbers.")

            if min_y >= max_y:
                raise ValueError("Min Y must be smaller than Max Y.")

        channel1_value = None
        channel2_value = None

        if method_value == gaintab.Method.MANUAL.value:
            try:
                channel1_value = int(channel1.get())
                channel2_value = int(channel2.get())
            except ValueError:
                raise ValueError("Channel numbers must be integers.")

            if channel1_value <= 0:
                raise ValueError("Channel 1 must be greater than zero.")

            if channel2_value <= 0:
                raise ValueError("Channel 2 must be greater than zero.")

            ## index instead of order number from 1 not 0
            channel1_value -= 1
            channel2_value -= 1

        gain.get_gain(
            path1,
            path2,
            align=align.get(),
            method=method_value,
            epsilon=epsilon_value,
            nperseg=nperseg_value,
            signal1_channel=channel1_value,
            signal2_channel=channel2_value,
            min_y=min_y,
            max_y=max_y
        )

    except Exception as e:
        messagebox.showerror("Analysis error", str(e))


def run_psd_analysis(signal1_path,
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
                     max_y):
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

        channel1_value = None
        channel2_value = None

        if not consider_all_channels1.get():
            try:
                channel1_value = int(signal1_channel.get())
                channel1_value -= 1
            except ValueError:
                raise ValueError("Channel 1 must be integer.")

        if not consider_all_channels2.get():
            try:
                channel2_value = int(signal2_channel.get())
                channel2_value -= 1
            except ValueError:
                raise ValueError("Channel 2 must be integer.")

        if epsilon_value <= 0:
            raise ValueError("Epsilon must be greater than zero.")

        if nperseg_value < 2:
            raise ValueError("Nperseg must be at least 2.")

        if auto_y_limit.get():
            min_y = None
            max_y = None
        else:
            try:
                min_y = float(min_y.get())
                max_y = float(max_y.get())
            except ValueError:
                raise ValueError("Y limits must be numbers.")

            if min_y >= max_y:
                raise ValueError("Min Y must be smaller than Max Y.")

        if not path2:
            psd.get_psd(path1, epsilon_value, nperseg_value, channel1_value, min_y, max_y)
        else:
            psd.get_multi_psd(path1, path2, align, epsilon_value, nperseg_value, channel1_value, channel2_value, min_y, max_y)

    except Exception as e:
        messagebox.showerror("Analysis error", str(e))


def run_psd_channels_analysis(signal_path, epsilon, nperseg, auto_y_limit, min_y, max_y):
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

        if auto_y_limit.get():
            min_y = None
            max_y = None
        else:
            try:
                min_y = float(min_y.get())
                max_y = float(max_y.get())
            except ValueError:
                raise ValueError("Y limits must be numbers.")

            if min_y >= max_y:
                raise ValueError("Min Y must be smaller than Max Y.")

        psd.get_psd_channels(path, epsilon_value, nperseg_value, min_y, max_y)

    except Exception as e:
        messagebox.showerror("Analysis error", str(e))


def get_gain_tab(notebook):
    return gaintab.gain_tab(notebook, import_file, run_gain_analysis)


def get_psd_tab(notebook):
    return psdtab.psd_tab(notebook, import_file, run_psd_analysis)


def get_psd_channels_tab(notebook):
    return psdtab.psd_tab_channels(notebook, import_file, run_psd_channels_analysis)