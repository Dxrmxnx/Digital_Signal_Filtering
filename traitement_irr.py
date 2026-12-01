
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from scipy.io import wavfile
from pathlib import Path

# ==========================================
# IMPORTATION DU SIGNAL AUDIO
# ==========================================

dossier = Path(__file__).parent
fichier_audio = dossier / "signal_filtre_IIR_1.wav"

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
# PARAMETRES DU FILTRE IIR
# ==========================================

# Famille du filtre
famille = "ellip"  # "butter", "cheby1", "cheby2", "ellip", "bessel"

# Type de filtre
type_filtre = "bandstop"  # "lowpass", "highpass", "bandpass", "bandstop"

# Frequences de coupure (Hz)
fc = [50, 150]

# Ordre du filtre
N = 10

# Parametres des ondulations (dB)
rp = 1
rs = 40


# ==========================================
# FONCTION DE CONCEPTION DU FILTRE
# ==========================================

def concevoir_filtre(N):

    if famille == "butter":
        sos = signal.butter(
            N, fc, btype=type_filtre,
            fs=fs, output="sos"
        )

    elif famille == "cheby1":
        sos = signal.cheby1(
            N, rp, fc, btype=type_filtre,
            fs=fs, output="sos"
        )

    elif famille == "cheby2":
        sos = signal.cheby2(
            N, rs, fc, btype=type_filtre,
            fs=fs, output="sos"
        )

    elif famille == "ellip":
        sos = signal.ellip(
            N, rp, rs, fc, btype=type_filtre,
            fs=fs, output="sos"
        )

    elif famille == "bessel":
        sos = signal.bessel(
            N, fc, btype=type_filtre,
            fs=fs, output="sos",
            norm="phase"
        )

    else:
        raise ValueError("Famille de filtre inconnue")

    return sos


# ==========================================
# APPLICATION DU FILTRE FINAL
# ==========================================

sos = concevoir_filtre(N)

# Filtrage du signal
y = signal.sosfilt(sos, x)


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
plt.title("Comparaison avant et apres filtrage IIR")
plt.legend()
plt.grid()
plt.xlim(0, fs/2)

plt.show()


# ==========================================
# REPONSE FREQUENTIELLE DU FILTRE
# ==========================================

f, H = signal.sosfreqz(
    sos,
    worN=2048,
    fs=fs
)

amplitude_db = 20 * np.log10(
    np.maximum(np.abs(H), 1e-10)
)

plt.figure(figsize=(12, 6))

plt.plot(f, amplitude_db)

plt.xlabel("Frequence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.title("Reponse frequentielle du filtre IIR")
plt.grid()
plt.xlim(0, fs/2)
plt.ylim(-100, 5)

plt.show()


# ==========================================
# SAUVEGARDE DU SIGNAL FILTRE
# ==========================================

y_normalise = y / max(np.max(np.abs(y)), 1e-12)

y_audio = np.int16(y_normalise * 32767)

wavfile.write(
    dossier / "signal_filtre_IIR_2.wav",
    fs,
    y_audio
)

print("Filtrage termine.")
print("Famille :", famille)
print("Type :", type_filtre)
print("Ordre :", N)
print("Filtrage termine.")
print("Fichier sauvegarde : signal_filtre_IIR_1.wav")
