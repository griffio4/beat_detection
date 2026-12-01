from scipy.io import wavfile
import numpy as np

def get_audio(filename: str) -> np.array:
    sample_rate, audio = wavfile.read(f"gztan_genres/songs/{filename}.wav")
    return audio

def get_sample_rate(filename: str) -> int:
    sample_rate, audio = wavfile.read(f"gztan_genres/songs/{filename}.wav")
    return sample_rate

def get_beats(filename: str) -> np.array:
    beats = []
    with open(f"gztan_genres/beats/{filename}") as file:
        buffer = file.readlines()
        for line in buffer:
            beat = line.split()
            beats.append([float(beat[0]), int(beat[1])])
    return np.array(beats)

print(get_beats("gtzan_rock_00087.beats"))