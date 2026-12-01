import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ==========================================
# PARAMETRES
# ==========================================

Bw = 1000               # Frequence de coupure (Hz)
fs = 4000               # Frequence d'echantillonnage

# Ordres des filtres a comparer
ordres = [2, 4, 6, 8, 15]

# ==========================================
# COMPARAISON DES FILTRES
# ==========================================

plt.figure(figsize=(12, 6))

for N in ordres:

    # Conception du filtre IIR Butterworth
    sos = signal.butter(
        N,
        Bw,
        btype="lowpass",
        fs=fs,
        output="sos"
    )

    # Calcul de la reponse frequentielle
    f, H = signal.sosfreqz(
        sos,
        worN=2048,
        fs=fs
    )

    # Conversion en decibels
    amplitude_db = 20 * np.log10(
        np.maximum(np.abs(H), 1e-10)
    )

    # Tracage
    plt.plot(f, amplitude_db, label=f"Ordre {N}")

# ==========================================
# AFFICHAGE
# ==========================================

plt.xlabel("Frequence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.title("Influence de l'ordre du filtre IIR Butterworth")

plt.legend()
plt.grid()
plt.ylim(-100, 5)
plt.xlim(0, fs/2)

plt.show()