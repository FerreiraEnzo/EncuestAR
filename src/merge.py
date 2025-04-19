import csv
import os
from constants import (
    FILE_DIRECTORY,
    DEFAULT_OUT,
    INDIVIDUAL_FILE,
    HOGAR_FILE,
)


def diferenciarArch(path):
    individual = []
    hogar = []
    for archivo in os.listdir(path):
        if archivo.startswith("usu_individual_"):
            individual.append(archivo)
        else:
            hogar.append(archivo)
    return individual, hogar


def UnirArchivos(archivos, salidaFinal=DEFAULT_OUT):
    ok = True
    with open(salidaFinal, "w", newline="") as salida:
        writer = csv.writer(salida, delimiter=";")
        for archivo in archivos:
            ruta_archivo = os.path.join(FILE_DIRECTORY, archivo)
            with open(ruta_archivo) as file:
                reader = csv.reader(file, delimiter=";")
                header = next(reader)
                if ok:
                    writer.writerow(header)
                    # ok controla que se escriba el encabezado una sola vez
                    ok = False
                for row in reader:
                    writer.writerow(row)


# si se quiere controlar el metodo por individual
if __name__ == "__main__":
    individual, hogar = diferenciarArch(FILE_DIRECTORY)
    UnirArchivos(individual, INDIVIDUAL_FILE)
    UnirArchivos(hogar, HOGAR_FILE)
