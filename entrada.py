from canal import Canal
from generador import Senal
from datos import cargar_configuracion

def pedir_float_positivo(mensaje, include_zero=False, maximo=None):
    """Pide al usuario un número decimal mayor que cero."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0 or (include_zero and valor == 0):
                if maximo is None or valor <= maximo:
                    return valor
            raise ValueError("El valor debe ser positivo y estar dentro del rango permitido.")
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

def configurar_canal_manual():
    """Función para pedir al usuario los parámetros del canal inalámbrico."""
    print("Ahora, ingrese los parámetros del canal inalámbrico:")
    snr_db = pedir_float_positivo("Ingrese el SNR en dB (por ejemplo, 10): ", include_zero=True)
    distancia = pedir_float_positivo("Ingrese la distancia en metros (por ejemplo, 10): ", include_zero=True)
    rebote = pedir_float_positivo("Ingrese el factor de rebote (por ejemplo, 0.5): ", include_zero=True, maximo=1.0)
    retardo = int(pedir_float_positivo("Ingrese el retardo en muestras (por ejemplo, 5): ", include_zero=True))
    return Canal(distancia_m=distancia, snr_db=snr_db, retardo_muestras=retardo, factor_rebote=rebote)

def elegir_diccionario(diccionarios):
    """Función para elegir un diccionario de parámetros de escenario."""
    print("Seleccione un escenario predefinido:")
    nombres = list(diccionarios.keys())  
    for i, nombre in enumerate(nombres, start=1):
        print(f"{i}. {nombre}")
    while True:
        try:
            opcion = int(input("Opción: "))
            if 1 <= opcion <= len(diccionarios):
                return diccionarios[nombres[opcion - 1]]
            else:
                raise ValueError("Opción inválida.")
        except ValueError as error:
            print(f"Error: {error}  Intente nuevamente.")

def configurar_canal():
    """Función para configurar el canal inalámbrico, ya sea manualmente o cargando una configuración guardada."""
    while True:
        print("Seleccione cómo desea configurar el canal:\n1. Manualmente\n2. Cargar preset de escenarios\nOpción:")
        opcion = input()
        if opcion == "1":
            return configurar_canal_manual()
        elif opcion == "2":
            escenarios = cargar_configuracion("escenarios.json")
            parametros= elegir_diccionario(escenarios)
            return Canal(distancia_m=parametros["distancia_m"], snr_db=parametros["snr_db"],
                         retardo_muestras=parametros["retardo_muestras"], factor_rebote=parametros["factor_rebote"])
        else:
            print("Opción inválida. Intente nuevamente.")
