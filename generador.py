class Senal:
    """Clase encargada de generar la señal de prueba (sinusoidal o cuadrada)."""

    def __init__(self, tipo, amplitud, frecuencia, duracion, fs):
        self.tipo = tipo
        self.amplitud = amplitud
        self.frecuencia = frecuencia
        self.duracion = duracion
        self.fs = fs

    def generar(self):
        """Genera el vector de tiempo y los valores de la señal."""
        