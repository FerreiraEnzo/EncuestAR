import pandas as pd
from .funciones_pag_3 import obtener_aglomerados


def cuantos_años(df_hogares):
    """
    Genera una lista de los años disponibles en el dataset.

    Args:
        df_hogares (DataFrame): Dataset completo o filtrado.

    Returns:
        list: Lista ordenada de años disponibles en el dataset más la opción "Todos".
    """
    return sorted(df_hogares["ANO4"].unique().tolist()) + ["Todos"]


def hogares_entrevistados(df_hogares):
    """
    Calcula la cantidad total ponderada de viviendas incluidas en el dataset.

    Args:
        df_hogares (DataFrame): Dataset ya filtrado por año o sin filtrar.

    Returns:
        float: Suma de la variable de ponderación que representa hogares entrevistados.
    """
    return df_hogares["PONDERA"].sum()


def material_predominante_pisos(df_hogares):
    """
    Calcula, para cada aglomerado, el material predominante en los pisos interiores
    de las viviendas utilizando la ponderación.

    Args:
        df_hogares (DataFrame): Dataset ya filtrado por año o sin filtrar.

    Returns:
        DataFrame: DataFrame con columnas 'AGLOMERADO' y 'Material Predominante',
                   mostrando el material predominante en pisos interiores por aglomerado.
    """

    agrupado = df_hogares.groupby(["AGLOMERADO", "IV3"])["PONDERA"].sum().reset_index()

    # Para cada aglomerado, busco el índice donde 'pondera' es mayor
    max_material_x_aglomerado = agrupado.groupby("AGLOMERADO")["PONDERA"].idxmax()

    # Me quedo solo con el material predominante de cada aglomerado y lo ordeno
    resultado = agrupado.loc[
        max_material_x_aglomerado, ["AGLOMERADO", "IV3"]
    ].sort_values("AGLOMERADO")

    materiales = {
        1: "Mosaico / Baldosa / Madera / Cerámica / Alfombra",
        2: "Cemento / Ladrillo fijo",
        3: "Ladrillo suelto / Tierra",
    }

    aglomerados = obtener_aglomerados()

    # Reemplazo valores numéricos por strings
    resultado["Material Predominante"] = resultado["IV3"].map(materiales)
    resultado["AGLOMERADO"] = resultado["AGLOMERADO"].map(aglomerados)
    # Elimino la columna IV3
    resultado = resultado[["AGLOMERADO", "Material Predominante"]]

    return resultado


def baño_en_el_hogar(df_hogares):
    df = df_hogares.copy()
    df["tiene_baño"] = df["IV9"] == 1
    agrupado = df.groupby("AGLOMERADO")
    proporciones = (
        agrupado.apply(
            lambda x: (x["tiene_baño"] * x["PONDERA"]).sum() / x["PONDERA"].sum()
        )
        * 100
    )
    aglomerados = obtener_aglomerados()
    resultado = proporciones.reset_index()
    resultado.columns = [
        "AGLOMERADO",
        "Proporcion de Hogares con baño dentro de la vivienda",
    ]

    return resultado


def cond_de_habitabilidad(df_hogares):
    # cuento la cantidad del pondera por cada condicion en cada aglomerado
    cuantos_x_algo = (
        df_hogares.groupby(["AGLOMERADO", "CONDICION_DE_HABITABILIDAD"])["PONDERA"]
        .sum()
        .reset_index(name="pondera")
    )

    # cantidad de viviendas por aglomerado (sin tener en cuenta la cond)
    total = df_hogares.groupby("AGLOMERADO")["PONDERA"].sum().reset_index(name="total")

    df_ponderado = pd.merge(cuantos_x_algo, total, on="AGLOMERADO")
    df_ponderado["porcentaje_ponderado"] = (
        100 * df_ponderado["pondera"] / df_ponderado["total"]
    )

    return df_ponderado.pivot(
        index="AGLOMERADO",  # Las filas serán los aglomerados
        columns="CONDICION_DE_HABITABILIDAD",  # Las columnas serán las diferentes condiciones
        values="porcentaje_ponderado",  # Los valores son los porcentajes calculados
    ).fillna(
        0
    )  # rellena con 0 los que no tienen nada
