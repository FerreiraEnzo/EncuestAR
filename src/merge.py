import csv
import os
from constants import (
    FILE_DIRECTORY,
    DEFAULT_OUT,
    INDIVIDUAL_FILE,
    HOGAR_FILE,
)


def diferenciarArch(path, start):
    files = []
    for archivo in os.listdir(path):
        if archivo.startswith(start):
            files.append(archivo)
    return files


def UnirArchivos(archivos, salidaFinal=DEFAULT_OUT):
    ok = True
    try:
        with open(salidaFinal, "w", newline="") as salida:
            writer = csv.writer(salida, delimiter=";")
            for archivo in archivos:
                ruta_archivo = os.path.join(FILE_DIRECTORY, archivo)
                try:
                    with open(ruta_archivo) as file:
                        reader = csv.reader(file, delimiter=";")
                        header = next(reader)
                        if ok:
                            writer.writerow(header)
                            # ok controla que se escriba el encabezado una sola vez
                            ok = False
                        for row in reader:
                            writer.writerow(row)
                except PermissionError:
                    print(
                        f"no se pudo acceder al archivo {ruta_archivo}, si en la proxima ejecucion quieres incorporarlo trata asegurate de tener los permisos suficientes."
                    )
                except FileNotFoundError:
                    print(f"El archivo {ruta_archivo} no fue encontrado.")
    except PermissionError:
        print(
            "No tienes permisos para escribir sobre esta ruta, porfavor intentelo devuelta una vez se asegure que la ruta donde desea escribir sea la correcta"
        )


# si se quiere controlar el metodo por individual
if __name__ == "__main__":
    hogar = diferenciarArch(FILE_DIRECTORY, "usu_hogar")
    individual = diferenciarArch(FILE_DIRECTORY, "usu_individual")
    UnirArchivos(individual, INDIVIDUAL_FILE)
    UnirArchivos(hogar, HOGAR_FILE)
