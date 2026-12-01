
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ==========================================
# PARAMETRES DU FILTRE
# ==========================================

N = 20                  # Ordre du filtre
NbTaps = N + 1          # Nombre de coefficients
Bw = 1000               # Frequence de coupure (Hz)
fs = 4 * Bw             # Frequence d'echantillonnage

# ==========================================
# DEFINITION DES FENETRES
# ==========================================

windows = {
    "Rectangulaire": "boxcar",
    "Hamming": "hamming",
    "Hann": "hann",
    "Bartlett": "bartlett",
    "Kaiser": ("kaiser", 5)
}

# ==========================================
# COMPARAISON DES REPONSES FREQUENTIELLES
# ==========================================

plt.figure(figsize=(12, 6))

for nom, fenetre in windows.items():

    # Conception du filtre FIR passe-bas
    h = signal.firwin(
        NbTaps,
        cutoff=Bw,
        window=fenetre,
        pass_zero="lowpass",
        fs=fs
    )

    # Calcul de la reponse frequentielle
    f, H = signal.freqz(h, worN=2048, fs=fs)

    # Conversion en decibels
    amplitude_db = 20 * np.log10(
        np.maximum(np.abs(H), 1e-10)
    )

    # Affichage
    plt.plot(f, amplitude_db, label=nom)

# ==========================================
# AFFICHAGE DU GRAPHIQUE
# ==========================================

plt.xlabel("Frequence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.title("Comparaison des fenetres FIR")
plt.legend()
plt.grid()
plt.ylim(-100, 5)
plt.xlim(0, fs/2)

plt.show()
