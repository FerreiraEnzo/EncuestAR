from constants import (
    ANO4,
    AGLOMERADO_HOGAR,
    MATERIAL_TECHUMBRE,
    HOGAR_FILE,
    PONDERA_HOGAR,
    TRIMESTRE,
)
import csv


def material_precario(seleccion):
    with open(HOGAR_FILE) as file:
        reader = csv.reader(file, delimiter=";")
        next(reader)

        # filtrar filas por el año seleccionado
        datos_x_año = [
            [
                row[ANO4],
                row[TRIMESTRE],
                row[AGLOMERADO_HOGAR],
                row[PONDERA_HOGAR],
                row[MATERIAL_TECHUMBRE],
            ]
            for row in reader
            if row[ANO4] == seleccion
        ]
    if datos_x_año == []:
        print("No hay datos para ese año.")
    else:
        datos_x_año = sorted(datos_x_año, key=lambda x: x[1], reverse=True)
        ultimo = datos_x_año[0][1]
        datos_x_año = filter(lambda x: x[1] == ultimo, datos_x_año)
        aglomerados = {}
        for row in datos_x_año:
            pondera = int(row[3])
            aglomerado = row[2]
            techumbre = row[4]
            if aglomerado not in aglomerados:
                # [precarias, toltal]
                aglomerados[aglomerado] = [0, 0]
            aglomerados[aglomerado][1] += pondera
            if techumbre == "Material precario":
                aglomerados[aglomerado][0] += pondera
        min_aglomerado = min(
            aglomerados.items(), key=lambda x: (x[1][0] / x[1][1]) * 100
        )[0]
        max_aglomerado = max(
            aglomerados.items(), key=lambda x: (x[1][0] / x[1][1]) * 100
        )[0]
        print(
            f"El aglomerado con mayor porcentaje de viviendas con material precario es: {max_aglomerado}."
        )
        print(
            f"El algomerado con menor porcentaje de viviendas con material precario es: {min_aglomerado}."
        )


if __name__ == "__main__":
    material_precario("2024")
