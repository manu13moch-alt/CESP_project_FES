import matplotlib.pyplot as plt

def dibujar_senal_tiempo(senal, titulo="Señal generada", limites_y=None):
    """Dibuja la señal en el tiempo. Si se pasan limites_y, usa esa escala vertical."""
    plt.figure(figsize=(8, 4))
    plt.plot(senal.t, senal.valores)
    if limites_y is not None:
        plt.ylim(limites_y)          # nos ceñimos a la escala que nos pasan
    plt.title(titulo)
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Amplitud")
    plt.grid(True)
    plt.show(block=False)
    plt.pause(0.1)
    return plt.gca().get_ylim()      # devolvemos la escala usada