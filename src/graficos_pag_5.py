import matplotlib.pyplot as plt
from src.funciones_pag_5 import calcular_tasa_de_desempleo

def grafico_tasa_de_desempleo(df, aglomerado):
    """
    Genera un gráfico de la tasa de desempleo por periodo para un aglomerado específico.

    Args:
        df (pd.DataFrame): DataFrame que contiene los datos de empleo.
        aglomerado (int): Código del aglomerado para filtrar los datos.

    Returns:
        matplotlib.pyplot: Objeto pyplot configurado con el gráfico listo para mostrar o guardar.
    """
    df_tasa = calcular_tasa_de_desempleo(df, aglomerado)

    plt.figure(figsize=(12, 6))
    plt.plot(df_tasa["PERIODO"], df_tasa["TASA_DESEMPLEO"], marker='o', color='red')
    plt.title(f"Tasa de Desempleo en el Aglomerado {aglomerado}")
    plt.xlabel("Periodo")
    plt.ylabel("Tasa de Desempleo (%)")
    plt.xticks(rotation=45)
    plt.grid()
    plt.tight_layout()

    return plt