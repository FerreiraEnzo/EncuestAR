import csv
from .constants import ANO4, TRIMESTRE, INDIVIDUAL_FILE

trimestres = []


def desdeHasta(path):
    try:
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
    except PermissionError:
        print("No tienes los permisos necesarios para trabajar sobre este archivo.")
    except StopIteration:
        return "99/2026", "0/1900"
