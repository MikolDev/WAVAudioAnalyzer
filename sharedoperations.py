import numpy as np
from scipy.io import wavfile
from scipy.signal import welch, correlate


def read_file(file):
    sample_rate, data = wavfile.read(file)

    if np.issubdtype(data.dtype, np.integer):
        info = np.iinfo(data.dtype)

        if info.min == 0:
            data = (data.astype(np.float64) - 128) / 128
        else:
            data = data.astype(np.float64) / max(abs(info.min), info.max)
    else:
        data = data.astype(np.float64)

    if data.ndim == 1:
        data = data[:, np.newaxis]

    return sample_rate, data


def check_sample_rates(fs1, fs2):
    if fs1 != fs2:
        raise ValueError("Sample rates are different.")
    

def correlation_align(sample_rate, signal1, signal2):
    correlation_window = int(sample_rate * 3)

    fragment1 = signal1[:correlation_window, 0]
    fragment2 = signal2[:correlation_window, 0]

    correlation = correlate(fragment1, fragment2, mode="full")

    offset = np.argmax(correlation) - (len(fragment2) - 1)

    # The same offset for all channels
    if offset > 0:
        signal1 = signal1[offset:, :]
        signal2 = signal2[:len(signal1), :]
    elif offset < 0:
        signal2 = signal2[abs(offset):, :]
        signal1 = signal1[:len(signal2), :]

    # Length trim
    length = min(len(signal1), len(signal2))

    signal1 = signal1[:length, :]
    signal2 = signal2[:length, :]

    return signal1, signal2


def estimate_welch_psd(signal, sample_rate, channel, nperseg):
    channels = signal.shape[1]

    if not 0 <= channel < channels:
        raise IndexError(
            f"Invalid channel: {channel + 1}. "
            f"Available channels: 1-{channels}."
        )

    return welch(signal[:, channel], fs=sample_rate, nperseg=nperseg)


def get_psd_from_all_channels(signal, sample_rate, channels, nperseg):
    psd_list = []

    for channel in range(channels):
        time_series, psd = estimate_welch_psd(signal, sample_rate, channel, nperseg)
        psd_list.append(psd)

    return time_series, psd_list


def get_psd_by_channel(signal, sample_rate, channel, nperseg):
    channels = signal.shape[1]

    if not 0 <= channel < channels:
        raise IndexError(
            f"Invalid channel: {channel + 1}. "
            f"Available channels: 1-{channels}."
        )

    time_series, psd = estimate_welch_psd(signal, sample_rate, channel, nperseg)
    return time_series, psd


def calculate_list_mean(mean_list):
    return np.mean(mean_list, axis=0)


def calculate_gain(psd1, psd2, epsilon):
    psd1 = normalize(psd1, epsilon)
    psd2 = normalize(psd2, epsilon)

    return 10 * np.log10(psd1 / psd2)


def normalize(psd, epsilon):
    return np.maximum(psd, epsilon)


def convert_to_db(psd):
    return 10 * np.log10(psd)
