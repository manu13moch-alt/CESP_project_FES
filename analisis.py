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