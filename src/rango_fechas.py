import csv
from .constants import FILE_DIRECTORY
from .merge import diferenciarArch


def consistencia_de_datos():
    """Comprueba que haya un par de datos de individuos y hogar por cada trimestre descargado

    Returns:
        tuple: POSICIONES----> 0: devuelve T o F si los archivos son consistentes.
                                |->EN CASO DE SER T:
                                |    1: Devuelve los trimestres y años de los archivos.
                                |->EN CASO DE SER F:
                                    1: Devuelve las inconsistencias de los archivos de Hogares.
                                    2: Devuelve las inconsistencias de los archivos de Individuos.
    """
    # se queda con el T... de los nombres de los archivos
    individual = set(
        map(
            lambda x: x.replace(".txt", "").split("_")[-1],
            diferenciarArch(FILE_DIRECTORY, "usu_individual"),
        )
    )
    hogares = set(
        map(
            lambda x: x.replace(".txt", "").split("_")[-1],
            diferenciarArch(FILE_DIRECTORY, "usu_hogar"),
        )
    )
    # si los 2 conjuntos son iguales entonces se confirma la consistencia de datos
    if hogares == individual:
        # El true en el ppal indica si se cumple o no la consistencia
        return (True, individual)
    # sino me fijo cuales estan en individuos que no estan en hogares y viceversa
    else:
        ind = hogares - individual
        hog = individual - hogares
        return (False, hog, ind)


def desde_hasta(trimestres):
    """Estaclece un rango entre fechas.

    Args:
        trimestres (set): trimestres disponibles(con sus años.)

    Returns:
        tuple: retorna la fechas del limite inferior y superior.
    """
    principios_de_trimestre = {"1": "1", "2": "4", "3": "7", "4": "10"}
    desde = min(trimestres)
    hasta = max(trimestres)
    desde = principios_de_trimestre[desde[1]] + "/20" + desde[2:]
    hasta = str((int(hasta[1]) * 3)) + "/20" + hasta[2:]
    return desde, hasta


if __name__ == "__main__":
    comprobar = consistencia_de_datos()
    if comprobar[0]:
        print("Consistencia de datos exitosa.")
        print(desde_hasta(comprobar[1]))
    else:
        for hogares in comprobar[1]:
            print(
                f"Faltan datos del año 20{hogares[2:]}, trimestre {hogares[1]}. \n -Archivo: usu_hogar_{hogares}"
            )
        for individuos in comprobar[2]:
            print(
                f"Faltan datos del año 20{individuos[2:]}, trimestre {individuos[1]}. \n -Archivo: usu_individual_{individuos}"
            )
