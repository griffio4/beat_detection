from scipy.io import wavfile
import numpy as np
from numpy.typing import NDArray
import matplotlib.pyplot as plt
import os
from typing import Iterable

def get_audio(filename: str, include_sample_rate = False) -> NDArray | tuple[NDArray, int]:
    sample_rate, audio = wavfile.read(f"gtzan_genres/songs/{filename}")
    if include_sample_rate:
        return audio, sample_rate
    else:
        return audio

def get_beats(filename: str) -> np.array:
    """beats[:, 0] contains beat timestamps, beats[:, 1] contains beat numbers"""
    beats = []
    with open(f"gtzan_genres/beats/{filename}") as file:
        buffer = file.readlines()
        for line in buffer:
            beat = line.split()
            beats.append([float(beat[0]), int(beat[1])])
    return np.array(beats)

def mass_import() -> list[tuple[np.array, np.array, int]]:
    """Gets all complete data from the data directories.
    Output is a list of tuples, where each tuple has the audio waveform, beat timestamps, beat numbers, and sample rate of each song"""
    audio_filenames = os.listdir("gtzan_genres/songs")
    split_filenames = [s.split(".") for s in audio_filenames]
    beat_filenames = [f"gtzan_{s[0]}_{s[1]}.beats" for s in split_filenames]

    data = []
    for i in range(len(audio_filenames)):
        if os.path.isfile(f"gtzan_genres/songs/{audio_filenames[i]}") and os.path.isfile(f"gtzan_genres/beats/{beat_filenames[i]}"):
            audio, sample_rate = get_audio(audio_filenames[i], include_sample_rate=True)
            beats = get_beats(beat_filenames[i])
            beat_times = beats[:, 0]
            beat_numbers = beats[:, 0]
            data.append([audio, beat_times, beat_numbers, sample_rate])
    return data

def plot_waveform(audio, beat_sequences: Iterable = None, beat_colors: Iterable[str] = None):
    if beat_sequences:
        if beat_colors:
            for i, beats in enumerate(beat_sequences):
                plt.scatter(beats / 30 * len(audio), np.ones(len(beats)) * np.max(audio) * (1+i/10), color=beat_colors[i], marker="v")
        else:
            for i, beats in enumerate(beat_sequences):
                plt.scatter(beats / 30 * len(audio), np.ones(len(beats)) * np.max(audio) * (1+i/10), marker="v")
    plt.plot(np.arange(len(audio)), audio, linewidth=.2)

def difference(audio):
    left_shift = audio[:-1]
    right_shift = audio[1:]
    return np.concatenate(([0], right_shift - left_shift))