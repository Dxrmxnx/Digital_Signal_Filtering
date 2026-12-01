import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ==========================================
# PARAMETRES
# ==========================================

Bw = 1000               # Frequence de coupure (Hz)
fs = 4000               # Frequence d'echantillonnage
N = 4                   # Ordre des filtres

rp = 1                  # Ondulation en bande passante (dB)
rs = 40                 # Attenuation en bande coupee (dB)

# ==========================================
# CONCEPTION DES FILTRES IIR
# ==========================================

# Filtre Butterworth
b_butter, a_butter = signal.butter(
    N,
    Bw,
    btype="lowpass",
    fs=fs
)

# Filtre Chebyshev de type I
b_cheby1, a_cheby1 = signal.cheby1(
    N,
    rp,
    Bw,
    btype="lowpass",
    fs=fs
)

# Filtre Chebyshev de type II
b_cheby2, a_cheby2 = signal.cheby2(
    N,
    rs,
    Bw,
    btype="lowpass",
    fs=fs
)

# Filtre elliptique
b_ellip, a_ellip = signal.ellip(
    N,
    rp,
    rs,
    Bw,
    btype="lowpass",
    fs=fs
)

# ==========================================
# COMPARAISON DES REPONSES FREQUENTIELLES
# ==========================================

f, H_butter = signal.freqz(
    b_butter, a_butter,
    worN=2048, fs=fs
)

f, H_cheby1 = signal.freqz(
    b_cheby1, a_cheby1,
    worN=2048, fs=fs
)

f, H_cheby2 = signal.freqz(
    b_cheby2, a_cheby2,
    worN=2048, fs=fs
)

f, H_ellip = signal.freqz(
    b_ellip, a_ellip,
    worN=2048, fs=fs
)

# ==========================================
# CONVERSION EN DECIBELS
# ==========================================

H_butter_db = 20 * np.log10(
    np.maximum(np.abs(H_butter), 1e-10)
)

H_cheby1_db = 20 * np.log10(
    np.maximum(np.abs(H_cheby1), 1e-10)
)

H_cheby2_db = 20 * np.log10(
    np.maximum(np.abs(H_cheby2), 1e-10)
)

H_ellip_db = 20 * np.log10(
    np.maximum(np.abs(H_ellip), 1e-10)
)

# ==========================================
# AFFICHAGE DU GRAPHIQUE
# ==========================================

plt.figure(figsize=(12, 6))

plt.plot(f, H_butter_db, label="Butterworth")
plt.plot(f, H_cheby1_db, label="Chebyshev I")
plt.plot(f, H_cheby2_db, label="Chebyshev II")
plt.plot(f, H_ellip_db, label="Elliptique")

plt.xlabel("Frequence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.title("Comparaison des familles de filtres IIR")

plt.legend()
plt.grid()
plt.ylim(-100, 5)
plt.xlim(0, fs/2)

plt.show()