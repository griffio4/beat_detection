from utils import *

if __name__ == "__main__":
    data = mass_import()
    song = data[0]
    audio = song[0]
    beats = song[1]
    audio_difference = difference(audio)

    plot_waveform(audio, [beats], ["black"])
    plt.show()