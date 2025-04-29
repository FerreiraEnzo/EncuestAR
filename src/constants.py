from pathlib import Path

# paths de distintas carpetas/archivos
DATA_PATH = Path(__file__).parent.parent
FILE_DIRECTORY = DATA_PATH / "files"
# path de salida(merge)
OUT_DIRECTORY = DATA_PATH / "data_out"
INDIVIDUAL_FILE = OUT_DIRECTORY / "indivuduales.csv"
HOGAR_FILE = OUT_DIRECTORY / "hogares.csv"
DEFAULT_OUT = OUT_DIRECTORY / "archCombinado.csv"
# path de archivos temporales
TEMP_FILE = DATA_PATH / "temp.csv"

# indices de columnas
AMBIENTES = 11
CAT_OCUP = 28
CH04 = 11
CH06 = 13
ESTADO = 27
HABITANTES = 64
IV6 = 16
IV7 = 17
IV8 = 19
IV9 = 20
IV10 = 21
NIVEL_ED = 26
V4 = 47

#indices seccion b
aglomerado_hogar = 7
aglomerado_individuo = 8
pondera_hogar = 8
pondera_individuo = 9
CH12 = 19

#indices diccionario 5 y 6
totalviviendas = 0
viviendaspropias = 1
viviendas2ocupsinbano = 2