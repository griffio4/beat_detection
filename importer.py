from scipy.io import wavfile
import numpy as np
import matplotlib.pyplot as plt

def get_audio(filename: str) -> np.array:
    sample_rate, audio = wavfile.read(f"gztan_genres/songs/{filename}")
    return audio

def get_sample_rate(filename: str) -> int:
    sample_rate, audio = wavfile.read(f"gztan_genres/songs/{filename}")
    return sample_rate

def get_beats(filename: str) -> np.array:
    beats = []
    with open(f"gztan_genres/beats/{filename}") as file:
        buffer = file.readlines()
        for line in buffer:
            beat = line.split()
            beats.append([float(beat[0]), int(beat[1])])
    return np.array(beats)


audio = get_audio("jazz.00008.wav")
# compute (discrete) derivative
audio_shifted = audio[1:]
audio = audio[:-1]
audio -= audio_shifted
# audio = np.abs(audio)

beats = get_beats("gtzan_jazz_00008.beats")
plt.plot(np.arange(len(audio)), audio, linewidth=.2)
plt.scatter(beats[:, 0] / 30 * len(audio), np.ones(len(beats)) * np.max(audio), color="black")
plt.show()