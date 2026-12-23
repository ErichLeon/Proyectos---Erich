"""Respuesta en frecuencia calculada de los filtros del lector EMG.

Usa los valores nominales del esquemático y op-amps ideales.
Ejecutar con: python respuesta_filtros.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

f = np.logspace(0, 4, 20001)
s = 2j * np.pi * f


def pasa_altos(r_realim, r_tierra, c):
    """Sallen-Key de 2.º orden, ganancia unitaria y capacitores iguales."""
    k = r_realim * r_tierra * c**2
    return s**2 * k / (s**2 * k + 2 * s * r_realim * c + 1)


def pasa_bajos(r, c_realim, c_tierra):
    """Sallen-Key de 2.º orden, ganancia unitaria y resistencias iguales."""
    return 1 / (s**2 * r**2 * c_realim * c_tierra + 2 * s * r * c_tierra + 1)


altos = pasa_altos(41.7e3, 48.7e3, 220e-9) * pasa_altos(17.4e3, 118e3, 220e-9)
bajos = pasa_bajos(3.3e3, 100e-9, 82e-9) * pasa_bajos(7.5e3, 100e-9, 15e-9)
db = 20 * np.log10(np.abs(altos * bajos))
banda = f[db >= db.max() - 3]
print(f"Banda a -3 dB: {banda[0]:.1f} Hz a {banda[-1]:.1f} Hz")

fig, ax = plt.subplots(figsize=(9, 4.5))
ax.axvspan(banda[0], banda[-1], color="#2a78d6", alpha=0.10)
ax.semilogx(f, db, color="#2a78d6", linewidth=2)
ax.axhline(-3, color="#666666", linewidth=1, linestyle="--")
ax.text(1.1, -1.5, "−3 dB", color="#444444", va="bottom")
ax.text(np.sqrt(banda[0] * banda[-1]), -30,
        f"Banda de paso\n{banda[0]:.0f}–{banda[-1]:.0f} Hz", ha="center", color="#222222")
ax.set(xlim=(1, 1e4), ylim=(-80, 5), xlabel="Frecuencia (Hz)", ylabel="Ganancia (dB)",
       title="Respuesta calculada de los filtros del lector EMG")
ax.set_xticks([1, 10, 100, 1000, 10000], ["1", "10", "100", "1 000", "10 000"])
ax.grid(color="#dddddd", linewidth=0.6)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("respuesta_filtros.png"), dpi=150)
