import pandas as pd
from .funciones_pag_3 import obtener_aglomerados

def cuantos_años(df_hogares):
    """Genera una lista de los años disponibles en el dataset.

    Returns:
        list: Lista de años.
    """
    return sorted(df_hogares["ANO4"].unique().tolist()) + ["Todos"]


def hogares_entrevistados(choice, df_hogares):
    """Recorre el dataset y devuelve cuantos hogares fueron entrevistados en ese año.

    Args:
        choice (str): Seleccion de año.
        df_hogares (dataframe): Dataset.

    Returns:
        int: Todos los hogares entrevistados.
    """
    if choice != "Todos":
        df_filtrado = df_hogares[df_hogares["ANO4"] == choice]
    else:
        df_filtrado = df_hogares
    return df_filtrado["PONDERA"].sum()

def material_predominante_pisos(path, año):
    """
    Recorre el archivo de hogares y calcula, para cada aglomerado, el material
    predominante en los pisos interiores de las viviendas.

    Args:
        path (str): ruta al dataset de hogares.
        año: año seleccionado o 'Todos'.

    Returns:
        dataframe: Número de aglomerado y material predominante.
    """
    df = pd.read_csv(path, delimiter=';')

    if año != "Todos":
        df = df[df["ANO4"] == int(año)]

    agrupado = df.groupby(["AGLOMERADO", "IV3"])["PONDERA"].sum().reset_index()
    
    # Para cada aglomerado, busco el índice donde 'pondera' es mayor
    max_material_x_aglomerado = agrupado.groupby("AGLOMERADO")["PONDERA"].idxmax()

    # Me quedo solo con el material predominante de cada aglomerado y lo ordeno
    resultado = agrupado.loc[max_material_x_aglomerado, ["AGLOMERADO", "IV3"]].sort_values("AGLOMERADO")

    materiales = {
        1: "Mosaico / Baldosa / Madera / Cerámica / Alfombra",
        2: "Cemento / Ladrillo fijo",
        3: "Ladrillo suelto / Tierra"
    }

    aglomerados = obtener_aglomerados()

    # Reemplazo valores numéricos por strings
    resultado["Material Predominante"] = resultado["IV3"].map(materiales)
    resultado["AGLOMERADO"] = resultado["AGLOMERADO"].map(aglomerados)
    # Elimino la columna IV3
    resultado = resultado[["AGLOMERADO", "Material Predominante"]]
    
    return resultado