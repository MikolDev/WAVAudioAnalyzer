import sharedoperations as so
import drawdiagrams as dd


def get_gain(signal1_path,
             signal2_path,
             method,
             align,
             epsilon,
             nperseg
             ):
    fs1, signal1 = so.read_file(signal1_path)
    fs2, signal2 = so.read_file(signal2_path)

    _, channels1 = signal1.shape
    _, channels2 = signal2.shape

    if channels1 != channels2 and method == "Average gain on corresponding channels":
        raise ValueError("Files have different number of channels.")

    so.check_sample_rates(fs1, fs2)
    sample_rate = fs1

    if align:
        signal1, signal2 = so.correlation_align(sample_rate, signal1, signal2)

    f1, psd1 = so.get_psd_from_all_channels(signal1, sample_rate, channels1, nperseg)
    _, psd2 = so.get_psd_from_all_channels(signal2, sample_rate, channels2, nperseg)

    if method == "Calculate average PSD across all channels":
        psd1_avg = so.calculate_list_mean(psd1)
        psd2_avg = so.calculate_list_mean(psd2)

        gain = so.calculate_gain(psd1_avg, psd2_avg, epsilon)
    elif method == "Average gain on corresponding channels":
        gain_channels = []

        for channel in range(channels1):
            channel_gain = so.calculate_gain(psd1[channel], psd2[channel], epsilon)
            gain_channels.append(channel_gain)

        gain = so.calculate_list_mean(gain_channels)
    else:
        raise ValueError("Unknown gain calculation method.")

    dd.draw_gain_graph(gain, f1, 10000, "Smoothed gain", "Frequency [Hz]", "Gain [dB]", method)
