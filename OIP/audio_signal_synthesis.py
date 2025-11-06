import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt

sampling_rate = 44100

def generate_sine_wave(frequency, duration, amplitude):
    """
    Генерира синусоидален сигнал.
    """
    num_samples = int(sampling_rate * duration)
    time = np.linspace(0, duration, num_samples, endpoint=False)
    audio_signal = amplitude * np.sin(2 * np.pi * frequency * time)
    return audio_signal

def generate_rectangular_wave(frequency, duration, amplitude):
    """
    Генерира правоъгълен сигнал.
    """
    num_samples = int(sampling_rate * duration)
    time = np.linspace(0, duration, num_samples, endpoint=False)
    audio_signal = amplitude * np.sign(np.sin(2 * np.pi * frequency * time))
    return audio_signal

def generate_asymetric_triangular_wave(frequency, duration, amplitude):
    """
    Генерира асиметричен триъгълен сигнал.
    """
    num_samples = int(sampling_rate * duration)
    time = np.linspace(0, duration, num_samples, endpoint=False)
    period = 1 / frequency
    audio_signal = amplitude * (2 * (time / period - np.floor(1/2 + time / period)))  # Асиметрична триъгълна вълна
    return audio_signal

def generate_symetric_triangular_wave(frequency, duration, amplitude):
    """
    Генерира симетричен триъгълен сигнал.
    """
    num_samples = int(sampling_rate * duration)
    time = np.linspace(0, duration, num_samples, endpoint=False)
    period = 1 / frequency
    audio_signal = amplitude * (2 * np.abs(2 * (time / period - np.floor(time / period + 0.5))) - 1)
    return audio_signal

def visualize_signal(audio_signal, duration, title="Audio signal"):
    """
    Визуализира аудио сигнал във времето.
    """
    time = np.linspace(0, duration, len(audio_signal), endpoint=False)
    plt.figure(figsize=(10, 6))
    plt.plot(time, audio_signal)
    plt.xlabel('Време [s]')
    plt.ylabel('Амплитуда')
    plt.title(title)
    plt.grid(True)
    plt.show()

def plot_positive_spectrum(signal, title="Signal Spectrum (Positive Frequencies Only)"):
    """
    Изчертава амплитудния спектър на сигнал, показва само положителни честоти.
    """
    signal_fft = np.fft.fft(signal)
    frequencies = np.fft.fftfreq(len(signal), 1 / sampling_rate)
    positive_frequencies = frequencies[:len(frequencies)//2]
    positive_signal_fft = 2.0 / len(signal) * np.abs(signal_fft[:len(signal)//2])

    plt.figure(figsize=(10, 6))
    plt.plot(positive_frequencies, positive_signal_fft)
    plt.xlabel('Честота [Hz]')
    plt.ylabel('Амплитуда')
    plt.title(title)
    plt.grid(True)
    plt.show()

def save_signal_to_wav(filename, signal):
    """
    Съхранява сигнал в WAV файл.
    """
    max_amplitude = np.max(np.abs(signal))
    normalized_signal = signal / max_amplitude
    wavfile.write(filename, sampling_rate, normalized_signal)

def main():
    """
    Основна функция, която генерира различни типове аудио сигнали, визуализира ги, чертае спектъра им и ги съхранява във файлове.
    """
    # Вземете последната цифра от факултетния номер за честотата
    faculty_number = 121224189  # Примерен факултетен номер
    last_digit = faculty_number % 10  # Последната цифра от факултетния номер
    frequency = 100 * last_digit  # Честота, основана на последната цифра от факултетния номер
    duration = 1  # Продължителност на сигнала в секунди
    amplitude = 1  # Амплитуда на сигнала

    audio_signal = generate_sine_wave(frequency, duration, amplitude)
    visualize_signal(audio_signal, duration, title="Sine Wave Signal")
    plot_positive_spectrum(audio_signal, title="Sine Wave Spectrum (positive frequencies only)")
    save_signal_to_wav("sine_wave.wav", audio_signal)

    audio_signal = generate_rectangular_wave(frequency, duration, amplitude)
    visualize_signal(audio_signal, duration, title="Rectangular Wave Signal")
    plot_positive_spectrum(audio_signal, title="Rectangular Wave Spectrum (positive frequencies only)")
    save_signal_to_wav("rectangular_wave.wav", audio_signal)

    audio_signal = generate_asymetric_triangular_wave(frequency, duration, amplitude)
    visualize_signal(audio_signal, duration, title="Asymmetric Triangular Wave Signal")
    plot_positive_spectrum(audio_signal, title="Asymmetric Triangular Wave Spectrum (positive frequencies only)")
    save_signal_to_wav("asymmetric_triangular_wave.wav", audio_signal)

    audio_signal = generate_symetric_triangular_wave(frequency, duration, amplitude)
    visualize_signal(audio_signal, duration, title="Symmetric Triangular Wave Signal")
    plot_positive_spectrum(audio_signal, title="Symmetric Triangular Wave Spectrum (positive frequencies only)")
    save_signal_to_wav("symmetric_triangular_wave.wav", audio_signal)

if __name__ == "_main_":
    main()