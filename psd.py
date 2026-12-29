import sharedoperations as so
import drawdiagrams as dd


def get_psd(signal1_path,
            epsilon,
            nperseg,
            min_y=None,
            max_y=None):
    fs, signal = so.read_file(signal1_path)

    _, channels = signal.shape

    f1, psd = so.get_psd_from_all_channels(signal, fs, channels, nperseg)

    psd_avg = so.calculate_list_mean(psd)

    psd_avg = so.normalize(psd_avg, epsilon)

    psd_db = so.convert_to_db(psd_avg)

    dd.draw_psd_graph(psd_db, f1, 10000, "PSD smoothed", "Frequency [Hz]", "PSD [dB/Hz]", "PSD", min_y, max_y)


def get_multi_psd(signal1_path,
                  signal2_path,
                  align,
                  epsilon,
                  nperseg,
                  min_y=None,
                  max_y=None):
    fs1, signal1 = so.read_file(signal1_path)
    fs2, signal2 = so.read_file(signal2_path)

    _, channels1 = signal1.shape
    _, channels2 = signal2.shape

    so.check_sample_rates(fs1, fs2)

    sample_rate = fs1

    if align:
        signal1, signal2 = so.correlation_align(sample_rate, signal1, signal2)

    f1, psd1 = so.get_psd_from_all_channels(signal1, sample_rate, channels1, nperseg)
    f2, psd2 = so.get_psd_from_all_channels(signal2, sample_rate, channels2, nperseg)

    psd_avg1 = so.calculate_list_mean(psd1)
    psd_avg2 = so.calculate_list_mean(psd2)

    psd_avg1 = so.normalize(psd_avg1, epsilon)
    psd_avg2 = so.normalize(psd_avg2, epsilon)

    psd_db1 = so.convert_to_db(psd_avg1)
    psd_db2 = so.convert_to_db(psd_avg2)

    dd.draw_psd_multi_graph(psd_db1, psd_db2, f1, 10000, "Frequency [Hz]", "PSD [dB/Hz]", "PSD - average", min_y, max_y)


def get_psd_channels(signal, epsilon, nperseg, min_y=None, max_y=None):
    fs, signal = so.read_file(signal)

    _, channels = signal.shape

    f1, psd_channels = so.get_psd_from_all_channels(signal, fs, channels, nperseg)

    psd_channels_db = []

    for psd_channel in psd_channels:
        psd_channel = so.normalize(psd_channel, epsilon)
        psd_channel = so.convert_to_db(psd_channel)
        psd_channels_db.append(psd_channel)

    dd.draw_psd_channels_graph(psd_channels_db,
                               f1,
                               10000,
                               "Frequency [Hz]",
                               "PSD [dB/Hz]",
                               "PSD - all channels",
                               min_y,
                               max_y)
