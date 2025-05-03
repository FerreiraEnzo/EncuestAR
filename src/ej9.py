from constants import (
    INDIVIDUAL_FILE,
    AGLOMERADO_INDIVIDUO,
    PONDERA_INDIVIDUO,
    NIVEL_ED,
    ANO4,
    CH06,
    TRIMESTRE,
)
import csv


def inicializar(aglomerado_x_trim, aglomerado, año, trim, nivel):
    """Inicializa el diccionario con respecto al aglomerado, año, trimestre y nivel.

    Args:
        aglomerado_x_trim (dicc): estructura a actualizar.
        aglomerado (str): aglomerado de la fila.
        año (str): año a actualizar.
        trim (str): trimestre a actualizar.
        nivel (str): nivel educativo a actualizar.
    """
    if aglomerado not in aglomerado_x_trim:
        aglomerado_x_trim[aglomerado] = {}

    if año not in aglomerado_x_trim[aglomerado]:
        aglomerado_x_trim[aglomerado][año] = {}

    if trim not in aglomerado_x_trim[aglomerado][año]:
        aglomerado_x_trim[aglomerado][año][trim] = {}

    if nivel not in aglomerado_x_trim[aglomerado][año][trim]:
        aglomerado_x_trim[aglomerado][año][trim][nivel] = 0


def procesar_datos(seleccion):
    """Retorna una tabla que contiene la cantidad de personas mayores de edad segun sus estudios alcanzados (no acumulativa) del aglomerado seleccionado.

    Args:
        seleccion (str): Aglomerado sobre el cual se procesan los datos.
    """
    try:
        aglomerado_x_trim = {}
        with open(INDIVIDUAL_FILE) as file:
            reader = csv.reader(file, delimiter=";")
            next(reader)
            for row in reader:
                if int(row[CH06]) >= 18:
                    aglomerado = row[AGLOMERADO_INDIVIDUO]
                    año = row[ANO4]
                    trim = row[TRIMESTRE]
                    nivel = row[NIVEL_ED]
                    pondera = int(row[PONDERA_INDIVIDUO])

                    # Inicializar si no existen
                    inicializar(aglomerado_x_trim, aglomerado, año, trim, nivel)

                    aglomerado_x_trim[aglomerado][año][trim][nivel] += pondera
        if seleccion in aglomerado_x_trim.keys():
            imprimir(aglomerado_x_trim[seleccion])
        else:
            print("Aglomerado no encontrado.")
    except PermissionError:
        print("No tienes permisos para leer este archivo.")


def centrar(algo):
    """Centra hacia la izquierda un dato pasado por parametro

    Args:
        algo (str/int/float/etc): Tipo de dato simple listo para centrar.

    Returns:
        str: Retorna el str con la cantidad de espacios a poner.
    """
    espacios = 20
    if not isinstance(algo, str):
        algo = str(algo)
        espacios -= len(algo)
    else:
        espacios -= len(algo)
    return algo + " " * espacios


def imprimir(aglomerado):
    """Imprime la tabla del diccionario pasado por parametro.

    Args:
        aglomerado (dic): aglomerado a imprimir.
    """
    header = [
        "Año",
        "Trimestre",
        "Primario incompleto",
        "Primario completo",
        "Secundario Incompleto",
        "Secundario completo",
        "Superior univ. incompleto",
        "Superior univ. completo",
        "Sin instruccion",
        "Ns/Nr",
    ]
    for title in header:
        print(centrar(title), end="|")
    print("\n" + "-" * 200)
    for año, trimestre in aglomerado.items():
        for trim, niveles in trimestre.items():
            print("\n" + centrar(año), end="|")
            print(centrar(trim), end="|")
            for nivel in range(9):
                nivel = str(nivel)
                if nivel in niveles.keys():
                    print(centrar(niveles[nivel]), end="|")
                else:
                    print(centrar(0), end="|")


if __name__ == "__main__":
    option = input("seleccione un aglomerado: ")
    procesar_datos(option)
