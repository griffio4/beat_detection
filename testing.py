from importer import *

if __name__ == "__main__":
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