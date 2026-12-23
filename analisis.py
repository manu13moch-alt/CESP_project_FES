import numpy as np

class Analizador:
    def calcular_potencia_media(self,senal):
     "Calcula la potencia media de la señal"
     potencia_media = np.mean(senal.valores ** 2)
     return potencia_media

    def calcular_MSE(self, senal, senal_mod):
        "Calcula el error cuadrático medio entre la señal original y la señal ruidosa"
        error_cuadratico= np.mean((senal.valores-senal_mod.valores)**2)
        return error_cuadratico

    def calcular_SNR(self, sin_ruido, recibida):
        """Calcula la SNR en dB."""
        ruido = recibida.valores - sin_ruido.valores
        potencia_senal = np.mean(sin_ruido.valores**2)
        potencia_ruido = np.mean(ruido**2)
        if potencia_ruido == 0:
            return float("inf")
        return 10 * np.log10(potencia_senal / potencia_ruido)

    def generar_reporte(self, original, sin_ruido, recibida):
        """Devuelve un diccionario con los resultados del análisis."""
        return {
            "potencia_original": self.calcular_potencia_media(original),
            "potencia_recibida": self.calcular_potencia_media(recibida),
            "MSE": self.calcular_MSE(original, recibida),
            "SNR": self.calcular_SNR(sin_ruido, recibida)
        }

    