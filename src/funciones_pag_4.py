import pandas as pd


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
