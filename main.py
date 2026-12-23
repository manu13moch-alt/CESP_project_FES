from generador import Senal
from canal import Canal
from entrada import pedir_senal, configurar_canal
from visualizacion import dibujar_comparacion
from analisis import Analizador
from datos import cargar_configuracion, guardar_configuracion, crear_config
import copy


def nueva_simulacion():
    """Función para iniciar una nueva simulación."""
    # Generamos la señal según los parámetros ingresados
    senal = pedir_senal()
    print("Muestras generadas:", len(senal.valores))
    canal = configurar_canal()
    return senal, canal

def ejecutar_simulacion(senal, canal):
    """Función para aplicar las distorsiones del canal, calular los datos y mostrarlos."""
    senal_mod=copy.deepcopy(senal)
    sin_ruido=copy.deepcopy(senal)
    sin_ruido.valores, senal_mod.valores = canal.aplicar_canal(senal.valores)

    
    analizador=Analizador()
    resultados=analizador.generar_reporte(senal,sin_ruido, senal_mod)
    print("\n--- Métricas de calidad en recepción ---")
    print(f"Potencia media de la señal original: {resultados['potencia_original']:.4f}")
    print(f"Potencia media de la señal recibida: {resultados['potencia_recibida']:.4f}")
    print(f"Error cuadrático medio (MSE): {resultados['MSE']:.6f}")
    print(f"Relación señal a ruido (SNR): {resultados['SNR']:.2f} dB")

    # Dibujamos la señal después de pasar por el canal
    dibujar_comparacion(senal, senal_mod, f"Señal original y recibida después de pasar por el canal")

def guardar_simulacion(senal, canal):
            """Función para guardar la configuración de la simulación en un archivo JSON."""
            guardado = input("Desea guardar la configuración actual? (s/n): ").lower()
            if guardado == 's':
                config = crear_config(senal, canal)
                ruta = input("Ingrese el nombre del archivo para guardar la configuración (por ejemplo, config.json): ")
                guardar_configuracion(config, ruta)
                print(f"Configuración guardada en {ruta}.")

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
            guardar_simulacion(senal, canal)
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

