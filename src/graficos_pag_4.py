from .funciones_pag_4 import baño_en_el_hogar
import pandas as pd
import matplotlib.pyplot as plt

def grafico_hogar_con_baño_en_la_vivienda(dataframe):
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