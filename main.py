from generador import Senal
from canal import Canal
from visualizacion import dibujar_senal


def main():
    """Inicio del simulador CESP."""
    amplitud = float(input("Ingrese la amplitud de la señal (por ejemplo, 1.0): "))
    frecuencia = float(input("Ingrese la frecuencia de la señal (por ejemplo, 5.0): "))
    duracion = float(input("Ingrese la duración de la señal (por ejemplo, 1.0): "))
    fs = int(input("Ingrese la frecuencia de muestreo (por ejemplo, 1000): "))
    senal = Senal("seno", amplitud=amplitud, frecuencia=frecuencia, duracion=duracion, fs=fs)
    print("Muestras generadas:", len(senal.valores))
    dibujar_senal(senal, f"Seno de {frecuencia} Hz")


if __name__ == "__main__":
    main()

