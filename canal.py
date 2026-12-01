class Canal:
    """Clase que simula las degradaciones del canal inalámbrico."""

    def __init__(self, distancia_m, snr_db, retardo_muestras=0, factor_rebote=0.0):
        self.distancia_m = distancia_m
        self.snr_db = snr_db
        self.retardo_muestras = retardo_muestras
        self.factor_rebote = factor_rebote

    def aplicar_atenuacion(self, senal):
        """Atenúa la señal según la distancia."""

    def aplicar_awgn(self, senal):
        """Añade ruido blanco gaussiano (AWGN)."""

    def aplicar_multitrayecto(self, senal):
        """Simula el rebote o reflexión retardada de la señal."""