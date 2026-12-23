import numpy as np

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
    
    def aplicar_canal(self, senal):
        """Aplica los tres efectos en orden."""
        atenuada = self.aplicar_atenuacion(senal)
        sin_ruido = self.aplicar_multitrayecto(atenuada)
        recibida = self.aplicar_awgn(sin_ruido)
        return sin_ruido, recibida
