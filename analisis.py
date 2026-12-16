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

    def calcular_SNR(self, senal, senal_mod):
       potencia_senal =np.mean (senal.valores**2)
       potencia_ruido = np.mean ((senal_mod.valores-senal.valores)**2)
       if potencia_ruido ==0:
          return 0
       snr=10*np.log10(potencia_senal/potencia_ruido)
       return snr

    def generar_reporte(self,senal,senal_mod):
       "Devuelve un diccionario con los resultados del análisis de la señal"
       return {
           "potencia_media": self.calcular_potencia_media(senal),
           "MSE": self.calcular_MSE(senal, senal_mod),
           "SNR": self.calcular_SNR(senal, senal_mod)
       }
    