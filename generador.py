import numpy as np


def pedir_float_positivo(mensaje, include_zero=False):
    """Pide al usuario un número decimal mayor que cero."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0 or (include_zero and valor == 0):
                return valor
            raise ValueError("El valor debe ser positivo.")
        except ValueError as error:
            print(f"Error: {error}  Intente nuevamente.")

class Senal:
    """Clase encargada de generar la señal de prueba (sinusoidal o cuadrada)."""

    def __init__(self, tipo, amplitud, frecuencia, duracion, fs):
        self.tipo = tipo
        self.amplitud = amplitud
        self.frecuencia = frecuencia
        self.duracion = duracion
        self.fs = fs
        numero_muestras = int(fs * duracion)
        if numero_muestras < 2:
            raise ValueError("La duración es demasiado corta: la señal no tendría muestras.")
        # Vector discreto donde esta definida la senal
        self.t = np.linspace(0, duracion, numero_muestras, endpoint=False)
        if self.tipo == 2:
            self.valores = self.generar_tren_pulsos()
        else:
            self.valores = self.generar_seno()

    def generar_seno(self):
        """Genera el vector de tiempo y los valores de la señal."""
        return self.amplitud*np.sin(2*np.pi*self.frecuencia*self.t)

    def generar_tren_pulsos(self):
        seno_base = np.sin(2 * np.pi * self.frecuencia * self.t)
        senal_pulso = np.where(seno_base >= 0, self.amplitud, 0.0)
        return senal_pulso

def pedir_tipo_senal():
    """Función para pedir al usuario el tipo de señal a generar."""
    print("Seleccione el tipo de señal a generar:\n1. Seno\n2. Tren de Pulsos\nOpción:")
    while True:
        try:
            opcion = int(input())
            if opcion != 1 and opcion != 2:
                raise ValueError("Opción inválida. Debe ser 1 o 2.")
            return opcion
        except ValueError as error:
            print(f"Error: {error}  Intente nuevamente.")

def pedir_senal():
    """Función para pedir al usuario los parámetros de la señal a generar."""
    while True:
        amplitud = pedir_float_positivo("Ingrese la amplitud de la señal (por ejemplo, 1.0): ")
        frecuencia = pedir_float_positivo("Ingrese la frecuencia de la señal (por ejemplo, 5.0): ")
        duracion = pedir_float_positivo("Ingrese la duración de la simulación (por ejemplo, 1.0): ")
        fs = frecuencia * 50
        tipo_senal = pedir_tipo_senal()
        try:
            return Senal(tipo_senal, amplitud=amplitud, frecuencia=frecuencia, duracion=duracion, fs=fs)
        except ValueError as error:
            print(f"Error: {error} Vuelva a introducir los datos.")