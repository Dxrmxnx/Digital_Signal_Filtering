
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ==========================================
# PARAMETRES
# ==========================================

Bw = 1000               # Frequence de coupure (Hz)
fs = 4000               # Frequence d'echantillonnage

# Ordres des filtres a comparer
ordres = [10, 20, 50, 100]

# ==========================================
# COMPARAISON DES FILTRES
# ==========================================

plt.figure(figsize=(12, 6))

for N in ordres:

    # Conception du filtre FIR avec fenetre Hamming
    h = signal.firwin(
        N + 1,
        cutoff=Bw,
        window="hamming",
        fs=fs,
        pass_zero="lowpass"
    )

    # Calcul de la reponse frequentielle
    f, H = signal.freqz(h, worN=2048, fs=fs)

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
plt.title("Influence de l'ordre du filtre FIR")
plt.legend()
plt.grid()
plt.ylim(-100, 5)
plt.xlim(0, fs/2)

plt.show()
