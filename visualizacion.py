import matplotlib.pyplot as plt

def dibujar_senal_tiempo(senal, titulo="Señal generada"):
    """Dibuja la señal en el dominio del tiempo."""
    plt.figure(figsize=(8, 4))
    plt.plot(senal.t, senal.valores)   # eje X = tiempo, eje Y = valores
    plt.title(titulo)
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Amplitud")
    plt.grid(True)
    plt.show(block=False)
    plt.pause(0.1)