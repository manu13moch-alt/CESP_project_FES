import json

def crear_config(senal, canal):
    """Junta los parámetros de la señal y del canal en un diccionario."""
    return {
        "senal": {"tipo": senal.tipo, "amplitud": senal.amplitud,
                  "frecuencia": senal.frecuencia, "duracion": senal.duracion},
        "canal": {"distancia_m": canal.distancia_m, "snr_db": canal.snr_db,
                  "retardo_muestras": canal.retardo_muestras, "factor_rebote": canal.factor_rebote},
    }

def guardar_configuracion(config, ruta="config.json"):
    """Guarda el diccionario de configuración en un fichero JSON."""
    with open(ruta, "w", encoding="utf-8") as fichero:
        json.dump(config, fichero, indent=4, ensure_ascii=False)


def cargar_configuracion(ruta="config.json"):
    """Lee un fichero JSON y devuelve su contenido como diccionario."""
    with open(ruta, "r", encoding="utf-8") as fichero:
        return json.load(fichero)