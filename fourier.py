Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# ============================================================
# Actividad Formativa 2
# Transformada de Fourier
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

... # ------------------------------------------------------------
... # Dominio del tiempo
... # ------------------------------------------------------------
... 
... fs = 1000           # Frecuencia de muestreo
... T = 1               # Duración (1 segundo)
... 
... t = np.linspace(0, T, fs, endpoint=False)
... 
... # ------------------------------------------------------------
... # Señales
... # ------------------------------------------------------------
... 
... # Señal senoidal
... 
... f = 50
... senal_seno = np.sin(2*np.pi*f*t)
... 
... # Pulso rectangular
... 
... pulso = signal.square(2*np.pi*5*t)
... 
... # Función escalón
... 
... escalon = np.heaviside(t-0.5,1)
... 
... # ------------------------------------------------------------
... # Transformada de Fourier
... # ------------------------------------------------------------
... 
... fft_seno = np.fft.fft(senal_seno)
... fft_pulso = np.fft.fft(pulso)
... fft_escalon = np.fft.fft(escalon)
... 
... frecuencia = np.fft.fftfreq(len(t),1/fs)
... 
... # ------------------------------------------------------------
... # Función para graficar
... # ------------------------------------------------------------
... 
... def mostrar(nombre, tiempo, espectro):
... 
    plt.figure(figsize=(12,5))

    plt.subplot(1,2,1)
    plt.plot(t, tiempo)
    plt.title(nombre)
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Amplitud")
    plt.grid()

    plt.subplot(1,2,2)
    plt.plot(frecuencia, np.abs(espectro))
    plt.title("Magnitud FFT")
    plt.xlabel("Frecuencia (Hz)")
    plt.ylabel("Magnitud")
    plt.grid()

    plt.tight_layout()
    plt.show()

# ------------------------------------------------------------
# Resultados
# ------------------------------------------------------------

mostrar("Señal senoidal",senal_seno,fft_seno)

mostrar("Pulso rectangular",pulso,fft_pulso)

mostrar("Función escalón",escalon,fft_escalon)

# ------------------------------------------------------------
# Propiedad de linealidad
# ------------------------------------------------------------

mezcla = senal_seno + pulso

fft_mezcla = np.fft.fft(mezcla)

mostrar("Suma de señales",mezcla,fft_mezcla)

