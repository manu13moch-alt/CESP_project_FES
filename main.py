from generador import Senal
from canal import Canal
from visualizacion import dibujar_senal_tiempo
from analisis import Analizador
import matplotlib.pyplot as plt
import copy

def pedir_float_positivo(mensaje, include_zero=False):
    """Función para pedir un número flotante al usuario con manejo de errores."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0 or (include_zero and valor == 0):
                return valor
            else:
                raise ValueError("El valor debe ser positivo.")
        except ValueError as error:
            print(f"Error: {error}  Intente nuevamente.")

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


def main():
    """Inicio del simulador CESP."""
    
    # Pedimos al usuario los parámetros de la señal a generar
    print("Bienvenido al simulador CESP\nPara comenzar, ingrese los parámetros de la señal a generar:")
    amplitud = pedir_float_positivo("Ingrese la amplitud de la señal (por ejemplo, 1.0): ")
    frecuencia = pedir_float_positivo("Ingrese la frecuencia de la señal (por ejemplo, 5.0): ")
    duracion = pedir_float_positivo("Ingrese la duración de la simulación (por ejemplo, 1.0): ")
    fs=frecuencia*50
    tipo_senal = pedir_tipo_senal()

    # Generamos la señal según los parámetros ingresados
    senal = Senal(tipo_senal, amplitud=amplitud, frecuencia=frecuencia, duracion=duracion, fs=fs)
    nombre_senal = "Seno" if tipo_senal == 1 else "Tren de pulsos"
    print("Muestras generadas:", len(senal.valores))
    limites_y = dibujar_senal_tiempo(senal, f"{nombre_senal} base de {frecuencia} Hz")

    # Pedimos al usuario los parámetros del canal inalámbrico
    print("Ahora, ingrese los parámetros del canal inalámbrico:")
    snr_db = pedir_float_positivo("Ingrese el SNR en dB (por ejemplo, 10): ", include_zero=True)
    distancia = pedir_float_positivo("Ingrese la distancia en metros (por ejemplo, 10): ", include_zero=True)
    rebote = pedir_float_positivo("Ingrese el factor de rebote (por ejemplo, 0.5): ", include_zero=True)
    retardo = int(pedir_float_positivo("Ingrese el retardo en muestras (por ejemplo, 5): ", include_zero=True   ))
    
    # Creamos el Canal con los parámetros ingresados y aplicamos la distorsión a la señal
    canal = Canal(distancia_m=distancia, snr_db=snr_db, retardo_muestras=retardo, factor_rebote=rebote)
    senal_mod=copy.deepcopy(senal)
    senal_mod.valores = canal.aplicar_atenuacion(senal_mod.valores)
    senal_mod.valores = canal.aplicar_multitrayecto(senal_mod.valores)  
    senal_mod.valores = canal.aplicar_awgn(senal_mod, canal.snr_db) 

    # Dibujamos la señal después de pasar por el canal
    dibujar_senal_tiempo(senal_mod, f"{nombre_senal} de {frecuencia} Hz después de pasar por el canal", limites_y=limites_y)
    plt.show()  # Mantener la ventana abierta hasta que el usuario la cierre


if __name__ == "__main__":
    main()

