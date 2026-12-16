import matplotlib.pyplot as plt

def dibujar_comparacion(senal_original, senal_recibida, titulo="Señal original y recibida"):
    """Dibuja la señal original y la recibida en la misma gráfica."""
    plt.figure(figsize=(10, 4))
    plt.plot(senal_recibida.t, senal_recibida.valores,
             color="tab:orange", alpha=0.6, linewidth=1, label="Recibida (tras el canal)")
    plt.plot(senal_original.t, senal_original.valores,
             color="tab:blue", linewidth=2, label="Original")
    plt.title(titulo)
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Amplitud")
    plt.legend(loc="upper right")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()