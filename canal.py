import numpy as np
from generador import pedir_float_positivo
from datos import cargar_configuracion

class Canal:
    """Clase que simula las degradaciones del canal inalámbrico."""

    def __init__(self, distancia_m, snr_db, retardo_muestras=0, factor_rebote=0.0):
        self.distancia_m = distancia_m
        self.snr_db = snr_db
        self.retardo_muestras = retardo_muestras
        self.factor_rebote = factor_rebote

    
    def aplicar_atenuacion(self, senal):
        """Atenúa la señal según la distancia."""
        # Si la distancia es muy corta (<= 1m), asumimos que no pierde fuerza
        if self.distancia_m <= 1:
            return senal.copy()
        
        #Creamos un factor de atenuación que según la distancia se atenue la amplitud de la señal
        factor_atenuacion = 1.0 / (self.distancia_m)
        return senal * factor_atenuacion
    
    def aplicar_awgn(self, senal):
        """Añade ruido blanco gaussiano (AWGN)."""
        potencia_senal = np.mean(senal**2)
        snr_lineal = 10**(self.snr_db / 10)
        potencia_ruido = potencia_senal / snr_lineal
        ruido = np.random.normal(0, np.sqrt(potencia_ruido), senal.shape)
        return senal + ruido


    def aplicar_multitrayecto(self, senal):
        """Simula el rebote o reflexión retardada de la señal."""
        if self.retardo_muestras <= 0 or self.factor_rebote == 0.0:
            return senal.copy()
        rebote = np.zeros_like(senal)

        # Desplazamos la señal hacia la derecha dejando ceros al principio
        # y la multiplicamos por el factor_rebote porque llega más débil
        if self.retardo_muestras < len(senal):
            rebote[self.retardo_muestras:] = senal[:-self.retardo_muestras] * self.factor_rebote
        return senal + rebote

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
