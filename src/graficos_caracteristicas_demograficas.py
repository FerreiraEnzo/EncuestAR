import pandas as pd
import matplotlib.pyplot as plt
from .constants import INDIVIDUAL_FILE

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