from .funciones_pag_4 import baño_en_el_hogar
import pandas as pd
import matplotlib.pyplot as plt

def grafico_hogar_con_baño_en_la_vivienda(dataframe):
    """
    Genera un gráfico de barras que muestra la proporción de hogares con baño dentro de la vivienda,
    desagregado por aglomerado.

    Parameters
    ----------
    dataframe : pandas.DataFrame
        DataFrame que contiene información sobre los hogares, incluyendo las columnas necesarias
        para calcular la proporción de hogares con baño ('IV9', 'PONDERA' y 'AGLOMERADO').

    Returns
    -------
    matplotlib.figure.Figure
        Objeto Figure de matplotlib con el gráfico de barras generado.
    """
    df = baño_en_el_hogar(dataframe)

    df = df.sort_values("AGLOMERADO")
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(
        df["AGLOMERADO"].astype(str),
        df["Proporcion de Hogares con baño dentro de la vivienda"],
        color="skyblue",
        edgecolor="black",
    )
    ax.set_xlabel("Aglomerado", fontsize=12)
    ax.set_ylabel("Proporción de Hogares con Baño (%)", fontsize=12)
    ax.set_title("Proporción de Hogares con Baño dentro de la Vivienda por Aglomerado", fontsize=14, weight="bold")
    return fig