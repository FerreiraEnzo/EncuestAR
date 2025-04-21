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
HABITANTES = 64
AMBIENTES = 26
CH06 = 14
NIVEL_ED = 27
v4 = 48
ESTADO = 27
CAT_OCUP = 28
CH04 = 11
