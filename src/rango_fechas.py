import csv
from .constants import ANO4, TRIMESTRE, INDIVIDUAL_FILE

trimestres = []


def desdeHasta(path):
    """Calcula el rango de fechas de un archivo.

    Args:
        path (str): Path del archivo.

    Returns:
        str: Retorna cuales son las fechas mas antiguas y mas recientes de los archivos.
    """
    principios_de_trimestre = {"1": "1", "2": "4", "3": "7", "4": "10"}
    with open(path) as file:
        reader = csv.reader(file, delimiter=";")
        header = next(reader)
        for row in reader:
            fecha = row[TRIMESTRE] + "/" + row[ANO4]
            trimestres.append(fecha)
    desde = min(trimestres)
    hasta = max(trimestres)
    desde = principios_de_trimestre[desde[0]] + desde[1:]
    hasta = str((int(hasta[0]) * 3)) + hasta[1:]
    return desde, hasta
