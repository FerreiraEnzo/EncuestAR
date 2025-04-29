import csv
from constants import CH12, aglomerado_hogar, aglomerado_individuo, totalviviendas, viviendaspropias, viviendas2ocupsinbano, pondera_hogar, pondera_individuo

def armardic5y6 ():
    dic_aglomerados = {}
    try:
        with open('hogar.csv', 'r', newline='', encoding='utf-8') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            try:
                next(reader)  # Saltar la primera fila (encabezados)
                for fila in reader:
                    agl = fila[aglomerado_hogar]
                    if agl not in dic_aglomerados:
                        dic_aglomerados[agl] = [0, 0, 0]
                    procesar5(dic_aglomerados, fila)
                    procesar6(dic_aglomerados, fila)
            except StopIteration:
                print("El archivo está vacío.")
    except PermissionError:
        print("No tienes permisos para escribir este archivo, por favor inténtalo de nuevo y asegúrate de tener dichos permisos.")

def procesar7 ():
    dic_aglomerados = {}
    try:
        with open('individuales.csv', 'r', newline='', encoding='utf-8') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            try:
                next(reader)
                for fila in reader:
                    agl = fila[aglomerado_individuo]
                    if agl not in dic_aglomerados:
                        dic_aglomerados[agl] = [0,0]
                    dic_aglomerados[agl][0] += int(fila[pondera_individuo])
                    if fila[CH12] in  ['7', '8']:
                        dic_aglomerados[agl][1] += int(fila[pondera_individuo])
                for agl in dic_aglomerados:
                    terciario = dic_aglomerados[agl][1]
                    if terciario > 0:
                        print(f"aglomerado: {agl} tiene {terciario} personas con terciario")
            except StopIteration:
                print("El archivo está vacío.")
    except PermissionError:
        print("No tienes permisos para escribir este archivo, por favor inténtalo de nuevo y asegúrate de tener dichos permisos.")