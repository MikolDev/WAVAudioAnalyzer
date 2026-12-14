import sharedoperations as so
import drawdiagrams as dd


def get_psd(signal_path,
            epsilon,
            nperseg):
    fs, signal = so.read_file(signal_path)

    _, channels = signal.shape

    f1, psd = so.get_psd_from_all_channels(signal, fs, channels, nperseg)

    psd_avg = so.calculate_list_mean(psd)

    psd_avg = so.normalize(psd_avg, epsilon)

    dd.draw_graph(psd_avg, f1, 10000, "PSD smoothed", "Frequency [Hz]", "PSD [Pa²/Hz]", "PSD", False)
