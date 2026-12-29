import sharedoperations as so
import drawdiagrams as dd


def get_psd(signal1_path,
            epsilon,
            nperseg,
            channel,
            min_y=None,
            max_y=None):
    fs, signal = so.read_file(signal1_path)

    _, channels = signal.shape

    if not channel:
        f1, psd = so.get_psd_from_all_channels(signal, fs, channels, nperseg)
        psd = so.calculate_list_mean(psd)
    else:
        f1, psd = so.get_psd_by_channel(signal, fs, channel, nperseg)

    psd = so.normalize(psd, epsilon)

    psd_db = so.convert_to_db(psd)

    dd.draw_psd_graph(psd_db, f1, 10000, "PSD smoothed", "Frequency [Hz]", "PSD [dB/Hz]", "PSD", min_y, max_y)


def get_multi_psd(signal1_path,
                  signal2_path,
                  align,
                  epsilon,
                  nperseg,
                  channel1,
                  channel2,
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

    if channel1 is None:
        f1, psd1 = so.get_psd_from_all_channels(
            signal1, sample_rate, channels1, nperseg
        )
        psd1 = so.calculate_list_mean(psd1)
    else:
        f1, psd1 = so.get_psd_by_channel(
            signal1, sample_rate, channel1, nperseg
        )

    if channel2 is None:
        f2, psd2 = so.get_psd_from_all_channels(
            signal2, sample_rate, channels2, nperseg
        )
        psd2 = so.calculate_list_mean(psd2)
    else:
        f2, psd2 = so.get_psd_by_channel(
            signal2, sample_rate, channel2, nperseg
        )

    psd1 = so.normalize(psd1, epsilon)
    psd2 = so.normalize(psd2, epsilon)

    psd_db1 = so.convert_to_db(psd1)
    psd_db2 = so.convert_to_db(psd2)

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
