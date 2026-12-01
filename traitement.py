
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from scipy.io import wavfile
from pathlib import Path

# ==========================================
# IMPORTATION DU SIGNAL AUDIO
# ==========================================

dossier = Path(__file__).parent
fichier_audio = dossier / "signal_filtre_1.wav"

fs, x = wavfile.read(fichier_audio)

# Conversion en flottants
if np.issubdtype(x.dtype, np.integer):
    x = x.astype(float) / max(abs(np.iinfo(x.dtype).min),
                              np.iinfo(x.dtype).max)
else:
    x = x.astype(float)

# Conversion stereo vers mono
if x.ndim == 2:
    x = np.mean(x, axis=1)

print("Frequence d'echantillonnage :", fs, "Hz")
print("Duree :", len(x)/fs, "secondes")

# ==========================================
# PARAMETRES DES FILTRES
# ==========================================

# Type de filtre
type_filtre = "bandstop"  # "lowpass", "highpass", "bandpass", "bandstop"

# Frequence de coupure (Hz)
fc = [20, 200]


# ==========================================
# FONCTION DE CONCEPTION DU FILTRE
# ==========================================

def concevoir_filtre(N, fenetre):

    h = signal.firwin(
        N + 1,
        cutoff=fc,
        window=fenetre,
        pass_zero=type_filtre,
        fs=fs
    )

    return h


# ==========================================
# APPLICATION DU FILTRE FINAL
# ==========================================

N = 2000
fenetre = ("kaiser", 5)  # Choix de la fenetre :
  # "hamming", "hann", "bartlett", "kaiser"

h = concevoir_filtre(N, fenetre)

# Filtrage du signal
y = signal.lfilter(h, 1.0, x)


# ==========================================
# COMPARAISON DES SPECTRES
# ==========================================

def calcul_spectre(s):

    S = np.fft.rfft(s)
    f = np.fft.rfftfreq(len(s), d=1/fs)

    amplitude = 2 * np.abs(S) / len(s)

    amplitude_db = 20 * np.log10(
        np.maximum(amplitude, 1e-10)
    )

    return f, amplitude_db


f_original, X_db = calcul_spectre(x)
f_filtre, Y_db = calcul_spectre(y)

plt.figure(figsize=(12, 6))

plt.plot(f_original, X_db, label="Signal original")
plt.plot(f_filtre, Y_db, label="Signal filtre")

plt.xlabel("Frequence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.title("Comparaison avant et apres filtrage")
plt.legend()
plt.grid()
plt.xlim(0, fs/2)
plt.show()

# ==========================================
# SAUVEGARDE DU SIGNAL FILTRE
# ==========================================

y_normalise = y / max(np.max(np.abs(y)), 1e-12)

y_audio = np.int16(y_normalise * 32767)

wavfile.write(
    dossier / "signal_filtre_2.wav",
    fs,
    y_audio
)

print("Filtrage termine.")
print("Fichier sauvegarde : signal_filtre_2.wav")
