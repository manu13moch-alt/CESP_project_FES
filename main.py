from generador import Senal
from canal import Canal
from visualizacion import dibujar_comparacion
from analisis import Analizador
from datos import guardar_configuracion,cargar_configuracion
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
    rebote = pedir_float_positivo("Ingrese el factor de rebote (por ejemplo, 0.5): ", include_zero=True)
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
def nueva_simulacion():
    """Función para iniciar una nueva simulación."""
    # Generamos la señal según los parámetros ingresados
    senal = pedir_senal()
    print("Muestras generadas:", len(senal.valores))
    canal = configurar_canal()
    return senal, canal

def ejecutar_simulacion(senal, canal):
    senal_mod=copy.deepcopy(senal)
    senal_mod.valores = canal.aplicar_atenuacion(senal_mod.valores)
    senal_mod.valores = canal.aplicar_multitrayecto(senal_mod.valores)  
    senal_mod.valores = canal.aplicar_awgn(senal_mod, canal.snr_db) 

    analizador=Analizador()
    resultados=analizador.generar_reporte(senal,senal_mod)
    print("\n--- Métricas de calidad en recepción ---")
    print(f"Potencia media de la señal original: {resultados['potencia_media']}")
    print(f"Error cuadrático medio (MSE): {resultados ['MSE']}")
    print(f"Relación señal a ruido (SNR): {resultados ['SNR']}")

    # Dibujamos la señal después de pasar por el canal
    dibujar_comparacion(senal, senal_mod, f"Señal original y recibida después de pasar por el canal")

def crear_config(senal, canal):
    """Junta los parámetros de la señal y del canal en un diccionario."""
    return {
        "senal": {"tipo": senal.tipo, "amplitud": senal.amplitud,
                  "frecuencia": senal.frecuencia, "duracion": senal.duracion},
        "canal": {"distancia_m": canal.distancia_m, "snr_db": canal.snr_db,
                  "retardo_muestras": canal.retardo_muestras, "factor_rebote": canal.factor_rebote},
    }

def main():
    """Inicio del simulador CESP."""
    
    # Pedimos al usuario los parámetros de la señal a generar
    print("Bienvenido al simulador CESP\n")
    while True:
        print("--Menu principal--\n1. Nueva simulación\n2. Cargar una configuración guardada\n3. Salir")
        opcion = input("Opción:")
        
        if opcion == "1":
            senal, canal = nueva_simulacion()
            ejecutar_simulacion(senal, canal)
            
            guardar_configuracion = input("Desea guardar la configuración actual? (s/n): ").lower()
            if guardar_configuracion == 's':
                from datos import guardar_configuracion
                config = crear_config(senal, canal)
                ruta = input("Ingrese el nombre del archivo para guardar la configuración (por ejemplo, config.json): ")
                guardar_configuracion(config, ruta)
                print(f"Configuración guardada en {ruta}.")
        elif opcion == "2":
            ruta = input("Ingrese el nombre del archivo de configuración a cargar (por ejemplo, config.json): ")
            try:
                config = cargar_configuracion(ruta)
                senal = Senal(config["senal"]["tipo"], config["senal"]["amplitud"], config["senal"]["frecuencia"], config["senal"]["duracion"], fs=config["senal"]["frecuencia"]*50)
                canal = Canal(config["canal"]["distancia_m"], config["canal"]["snr_db"], config["canal"]["retardo_muestras"], config["canal"]["factor_rebote"])
            except FileNotFoundError:
                print(f"Error: no existe el archivo '{ruta}'.")
                continue
            except (KeyError, ValueError):
                print(f"Error: el archivo '{ruta}' no tiene el formato correcto.")
                continue
            ejecutar_simulacion(senal, canal)
        elif opcion == "3":
            print("Saliendo del simulador.")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    main()

