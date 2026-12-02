import numpy as np

class Senal:
    """Clase encargada de generar la señal de prueba (sinusoidal o cuadrada)."""

    def __init__(self, tipo, amplitud, frecuencia, duracion, fs):
        self.tipo = tipo.lower()
        self.amplitud = amplitud
        self.frecuencia = frecuencia
        self.duracion = duracion
        self.fs = fs
        # Vector discreto donde esta definida la senal
        self.t = np.linspace(0,duracion,fs*duracion,endpoint=False)
        if self.tipo == "pulso":
            self.valores = self.generar_pulso()
        else:
            self.valores = self.generar_seno()

    def generar_seno(self):
        """Genera el vector de tiempo y los valores de la señal."""
        return self.amplitud*np.sin(2*np.pi*self.frecuencia*self.t)

    def generar_pulso(self):
        return