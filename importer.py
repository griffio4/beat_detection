from scipy.io import wavfile
import numpy as np
from numpy.typing import NDArray
import matplotlib.pyplot as plt
import os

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
    Output is a list of tuples, where each tuple has the audio waveform, beat array and sample rate of each song"""
    audio_filenames = os.listdir("gtzan_genres/songs")
    split_filenames = [s.split(".") for s in audio_filenames]
    beat_filenames = [f"gtzan_{s[0]}_{s[1]}.beats" for s in split_filenames]

    data = []
    for i in range(len(audio_filenames)):
        if os.path.isfile(f"gtzan_genres/songs/{audio_filenames[i]}") and os.path.isfile(f"gtzan_genres/beats/{beat_filenames[i]}"):
            audio, sample_rate = get_audio(audio_filenames[i], include_sample_rate=True)
            beats = get_beats(beat_filenames[i])
            data.append([audio, beats, sample_rate])
    return data


data = mass_import()
print(data)