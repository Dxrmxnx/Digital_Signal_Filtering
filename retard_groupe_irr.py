import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ==========================================
# PARAMETRES
# ==========================================

Bw = 1000               # Frequence de coupure (Hz)
fs = 4000               # Frequence d'echantillonnage
N = 4                   # Ordre du filtre

rp = 1                  # Ondulation bande passante (dB)
rs = 40                 # Attenuation bande attenuee (dB)

# ==========================================
# CONCEPTION DES FILTRES
# ==========================================

filtres = {
    "Butterworth": signal.butter(N, Bw, btype="lowpass",
                                 fs=fs),

    "Chebyshev I": signal.cheby1(N, rp, Bw, btype="lowpass",
                                 fs=fs),

    "Chebyshev II": signal.cheby2(N, rs, Bw, btype="lowpass",
                                  fs=fs),

    "Elliptique": signal.ellip(N, rp, rs, Bw, btype="lowpass",
                               fs=fs)
}

# ==========================================
# CALCUL DU RETARD DE GROUPE
# ==========================================

plt.figure(figsize=(12, 6))

for nom, (b, a) in filtres.items():

    f, retard = signal.group_delay(
        (b, a),
        w=2048,
        fs=fs
    )

    plt.plot(f, retard / fs, label=nom)

# ==========================================
# AFFICHAGE
# ==========================================

plt.xlabel("Frequence (Hz)")
plt.ylabel("Retard de groupe (s)")
plt.title("Retard de groupe des filtres IIR")

plt.legend()
plt.grid()
plt.xlim(0, fs/2)

plt.show()