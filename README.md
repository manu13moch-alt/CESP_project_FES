# CESP · Channel Emulation Software in Python

Proyecto final de FES (UAB, curso 2026-2027).
Equipo: Patricia Momboise, Gonzalo Huanay y Manu Moya.

CESP simula cómo se degrada una señal al viajar por un canal inalámbrico.
Genera una señal de prueba (seno o tren de pulsos), le aplica atenuación por
distancia, ruido AWGN y multitrayecto, y compara la señal original con la
recibida mediante una gráfica y métricas de calidad (potencia, MSE y SNR).

## Requisitos
- Python 3.10 o superior
- NumPy y Matplotlib

## Instalación
pip install -r requirements.txt

## Ejecución
python main.py

## Uso
1. **Nueva simulación:** introduce los parámetros de la señal y configura el
   canal a mano o eligiendo un escenario predefinido (`escenarios.json`).
   Al terminar, puedes guardar la configuración en un fichero JSON.
2. **Cargar una configuración guardada:** escribe el nombre del fichero JSON
   (por ejemplo, `config.json`) para repetir una simulación.
3. **Salir.**

## Estructura
| Fichero | Función |
|---|---|
| `main.py` | Menú principal y entrada de datos |
| `generador.py` | Clase `Senal`: genera el seno o el tren de pulsos |
| `canal.py` | Clase `Canal`: atenuación, AWGN y multitrayecto |
| `analisis.py` | Clase `Analizador`: potencia, MSE y SNR |
| `visualizacion.py` | Gráfica comparativa de la señal original y la recibida |
| `datos.py` | Lectura y escritura de ficheros JSON |
| `escenarios.json` | Escenarios de canal predefinidos |
| `config.json` | Ejemplo de configuración guardada |

## Estado
Versión beta (entrega L3). Pendiente: gráfica en frecuencia (FFT), más
validaciones y pruebas.
