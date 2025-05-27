import pandas as pd
import matplotlib.pyplot as plt
from .funciones_de_caract_demograficas import (
    edad_promedio_x_aglomerado,
    ultimo_periodo
)
from .constants import INDIVIDUAL_FILE

def grafico_edad_promedio_x_aglomerado(path):
    """
    Genera un gráfico de barras con la edad promedio por aglomerado.
    
    Args:
        path (str): Ruta al archivo CSV de individuos.
        
    Return:
        - figura: Figura del gráfico para mostrar en Streamlit.
        - año (int): Último año disponible del path.
        - trimestre (int): Último trimestre disponible del path.
    """
    año, trimestre = ultimo_periodo(path)
    df = edad_promedio_x_aglomerado(path, año, trimestre)

    # Ordeno por código de aglomerado (de menor a mayor)
    df = df.sort_values("Aglomerado")

    # Creo figura y ejes
    figura, ax = plt.subplots(figsize=(12, 6))

    # Eje x: número (str) de aglomerados. Eje Y: Edad promedio
    ax.bar(df["Aglomerado"].astype(str), df["Edad Promedio"], color="skyblue", edgecolor="black")

    # Personalizo los textos de los ejes y el principal
    ax.set_xlabel("Código de Aglomerado", fontsize=12)
    ax.set_ylabel("Edad Promedio", fontsize=12)
    ax.set_title("Edad Promedio por Aglomerado", fontsize=14, weight="bold")

    return figura, año, trimestre
    
def grafico_mediana_y_media_edad(path):
    df = pd.read_csv(path, sep=";")
    resumen = df.groupby(["ANO4", "TRIMESTRE"])["CH06"].agg(["mean", "median"]).reset_index()
    resumen.columns = ["AÑO", "TRIMESTRE", "EDAD MEDIA", "MEDIANA EDAD"]

    # Convertir el año y trimestre a un formato de periodo
    resumen["periodo"] = resumen["AÑO"].astype(str) + " T" + resumen["TRIMESTRE"].astype(str)

    # Configurar el gráfico
    plt.figure(figsize=(12, 6))
    plt.plot(resumen["periodo"], resumen["EDAD MEDIA"], marker='o', label="Edad Media", color='blue')
    plt.plot(resumen["periodo"], resumen["MEDIANA EDAD"], marker='x', label="Mediana Edad", color='orange')

    # Personalizar el gráfico
    plt.title("Edad Media y Mediana por Periodo")
    plt.xlabel("Periodo (año - trimestre)")
    plt.ylabel("Edad")
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid()
    plt.tight_layout()
    
    return plt

grafico_mediana_y_media_edad(INDIVIDUAL_FILE)