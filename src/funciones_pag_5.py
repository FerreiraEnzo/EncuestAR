import pandas as pd

def calcular_tasa_de_desempleo(df, aglomerado):
    """
    Calcula la tasa de desempleo (%) por período a partir de un DataFrame con datos individuales.

    Parámetros:
    -----------
    df : pandas.DataFrame
        DataFrame que contiene la información individual. Debe tener al menos las columnas:
        - 'AGLOMERADO' : código del aglomerado geográfico
        - 'ESTADO'     : estado de actividad (1 = ocupado, 2 = desocupado)
        - 'PONDERA'    : factor de ponderación para cada registro
        - 'ANO4'       : año de la encuesta
        - 'TRIMESTRE'  : trimestre de la encuesta

    aglomerado : int
        Código del aglomerado para filtrar. Si es 0, calcula la tasa para todo el país.

    Retorna:
    --------
    pandas.DataFrame
        DataFrame con columnas:
        - 'PERIODO'       : string concatenando año y trimestre (ejemplo: "2023 T1")
        - 'TASA_DESEMPLEO': tasa de desempleo en porcentaje para ese período

    Notas:
    ------
    La tasa de desempleo se calcula como:
        (Desocupados ponderados) / (Población económicamente activa ponderada) * 100
    donde la población económicamente activa (PEA) incluye ocupados y desocupados.
    """

    df_filtrado = df.copy()

    #filtro por aglomerado si no se seleccionó el nivel país
    if aglomerado != 0:
        df_filtrado = df[df["AGLOMERADO"] == aglomerado]

    #filtro por ocupados y desocupados
    df_filtrado = df_filtrado[df_filtrado["ESTADO"].isin([1, 2])]

    # creo columna periodo
    df_filtrado["PERIODO"] = df_filtrado["ANO4"].astype(str) + " T" + df_filtrado["TRIMESTRE"].astype(str)

    agrupado = df_filtrado.groupby("PERIODO").apply(lambda x: pd.Series({
        "OCUPADOS": x[x["ESTADO"] == 1]["PONDERA"].sum(),
        "DESOCUPADOS": x[x["ESTADO"] == 2]["PONDERA"].sum(),
    })).reset_index()

    agrupado["TASA_DESEMPLEO"] = (agrupado["DESOCUPADOS"] / (agrupado["OCUPADOS"] + agrupado["DESOCUPADOS"])) * 100

    return agrupado[["PERIODO", "TASA_DESEMPLEO"]]
