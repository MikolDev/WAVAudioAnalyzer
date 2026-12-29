import sharedoperations as so
import drawdiagrams as dd
from tabs.gaintab import Method


def get_gain(signal1_path,
             signal2_path,
             method,
             align,
             epsilon,
             nperseg,
             signal1_channel=None,
             signal2_channel=None,
             min_y=None,
             max_y=None
             ):
    fs1, signal1 = so.read_file(signal1_path)
    fs2, signal2 = so.read_file(signal2_path)

    _, channels1 = signal1.shape
    _, channels2 = signal2.shape

    if channels1 != channels2 and method == Method.AVG_CORRESPONDING.value:
        raise ValueError("Files have different number of channels.")

    so.check_sample_rates(fs1, fs2)
    sample_rate = fs1

    if align:
        signal1, signal2 = so.correlation_align(sample_rate, signal1, signal2)

    if method == Method.AVG_ALL.value:
        f1, psd1 = so.get_psd_from_all_channels(signal1, sample_rate, channels1, nperseg)
        _, psd2 = so.get_psd_from_all_channels(signal2, sample_rate, channels2, nperseg)

        psd1_avg = so.calculate_list_mean(psd1)
        psd2_avg = so.calculate_list_mean(psd2)

        gain = so.calculate_gain(psd1_avg, psd2_avg, epsilon)

    elif method == Method.AVG_CORRESPONDING.value:
        f1, psd1 = so.get_psd_from_all_channels(signal1, sample_rate, channels1, nperseg)
        _, psd2 = so.get_psd_from_all_channels(signal2, sample_rate, channels2, nperseg)

        gain_channels = []

        for channel in range(channels1):
            channel_gain = so.calculate_gain(psd1[channel], psd2[channel], epsilon)
            gain_channels.append(channel_gain)

        gain = so.calculate_list_mean(gain_channels)

    elif method == Method.MANUAL.value:
        f1, psd1 = so.get_psd_by_channel(signal1, sample_rate, signal1_channel, nperseg)
        _, psd2 = so.get_psd_by_channel(signal2, sample_rate, signal2_channel, nperseg)

        gain = so.calculate_gain(psd1, psd2, epsilon)

    else:
        raise ValueError("Unknown gain calculation method.")

    dd.draw_gain_graph(gain, f1, 10000, "Smoothed gain", "Frequency [Hz]", "Gain [dB]", method, min_y, max_y)
