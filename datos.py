import json

def guardar_configuracion(config, ruta="config.json"):
    """Guarda el diccionario de configuración en un fichero JSON."""
    with open(ruta, "w", encoding="utf-8") as fichero:
        json.dump(config, fichero, indent=4, ensure_ascii=False)


def cargar_configuracion(ruta="config.json"):
    """Lee un fichero JSON y devuelve su contenido como diccionario."""
    with open(ruta, "r", encoding="utf-8") as fichero:
        return json.load(fichero)