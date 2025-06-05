import matplotlib.pyplot as plt
from src.funciones_pag_5 import calcular_tasa_de_desempleo, calcular_tasa_empleo
from src.constants import CORDS
import json
import folium


def grafico_desocupados_por_nivel(df_resultado, año, trimestre):
    """
    Genera un gráfico de torta (pie chart) que visualiza la distribución
    de personas desocupadas según su nivel educativo alcanzado.

    Args:
        df_resultado (pd.DataFrame): DataFrame con columnas 'NIVEL_ED' y 'Cantidad de personas',
        año (int): Año correspondiente a los datos visualizados.
        trimestre (int): Trimestre correspondiente a los datos visualizados.

    Returns:
        Fig (Mathplotlib.figure): Objeto que representa el gráfico de torta generado.
    """

    niveles_ed = {
        1: "Primario incompleto",
        2: "Primario completo",
        3: "Secundario incompleto",
        4: "Secundario completo",
        5: "Superior Universitario incompleto",
        6: "Superior Universitario completo",
        7: "Sin instrucción",
        9: "Ns/Nr",
    }
    df_resultado["Nivel educativo"] = df_resultado["NIVEL_ED"].map(niveles_ed)

    # Ordeno columnas
    df_resultado = df_resultado[["Nivel educativo", "Cantidad de personas"]]

    # Colores personalizados (uno por categoría)
    colores = [
        "#93748A",  # Primario incompleto
        "#77BA99",  # Primario completo
        "#5C9096",  # Secundario incompleto
        "#F9D4BB",  # Secundario completo
        "#AA6F72",  # Superior univ. incompleto
        "#C8BFC7",  # Superior univ. completo
        "#80AF4E",  # Sin instrucción
        "#E0D68A",  # Ns/Nr
    ]

    fig, ax = plt.subplots(figsize=(8, 6))

    total = df_resultado["Cantidad de personas"].sum()

    wedges, texts, autotexts = ax.pie(
        df_resultado["Cantidad de personas"],
        colors=colores,
        # Pongo condición de que si el valor es menor al 2% no se visualice la etiqueta
        autopct=lambda p: f"{p:.1f}%\n({int(p * total / 100):,})" if p > 2 else "",
        textprops={"fontsize": 8, "weight": "medium"},
        startangle=90,
    )

    # Referencia con colores y etiquetas
    ax.legend(
        wedges,
        df_resultado["Nivel educativo"],
        title="Nivel educativo",
        loc="center left",
        bbox_to_anchor=(1, 0.5),
        fontsize=9,
        title_fontsize=10,
    )

    ax.set_title(
        f"Personas desocupadas según nivel educativo:\nAño {año} - Trimestre {trimestre}",
        fontsize=12,
        weight="bold",
    )

    plt.tight_layout()
    return fig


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
    plt.plot(df_tasa["PERIODO"], df_tasa["TASA_DESEMPLEO"], marker="o", color="red")
    plt.title(f"Tasa de Desempleo en el Aglomerado {aglomerado}")
    plt.xlabel("Periodo")
    plt.ylabel("Tasa de Desempleo (%)")
    plt.xticks(rotation=45)
    plt.grid()
    plt.tight_layout()

    return plt


def grafico_tasa_empleo(df, aglomerado_cod_nombre, aglomerado=None):
    """
    Genera un gráfico de la tasa de empleo por trimestre a lo largo del tiempo.

    Si se especifica un aglomerado, se filtran los datos antes de calcular la tasa.
    El gráfico incluye una línea de tiempo con la evolución de la tasa de empleo.

    Args:
        df (pandas.DataFrame): DataFrame que contiene las columnas 'ANO4', 'TRIMESTRE',
            'TASA_EMPLEO', 'PERIODO'.
        aglomerado_cod_nombre (dict): Diccionario con claves numéricas de aglomerado y
            valores con sus nombres (cod:nombre).
        aglomerado (int or None, optional): Código del aglomerado a filtrar. Si es None,
            se calcula para todo el país.
    """
    if aglomerado is not None:
        df = df[df["AGLOMERADO"] == aglomerado]

    tasas = calcular_tasa_empleo(df)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(tasas["PERIODO"], tasas["TASA_EMPLEO"], marker="o")
    ax.set_xlabel("Periodo (Trimestre y Año)")
    ax.set_ylabel("Tasa de Empleo (%)")
    ax.set_title(
        "Evolución de la Tasa de Empleo"
        + (
            f" - {aglomerado_cod_nombre[aglomerado]}"
            if aglomerado
            else " - Todo el País"
        )
    )
    ax.grid(True)
    plt.tight_layout()
    return fig


def mapa_tasas(choice, index, color):
    """Genera el mapa a imprimir en base a un aglomerado.

    Args:
        choice (str): Nombre del aglomerado elegido.
        index (int): Codigo del aglomerado elegido.
        color (str): Color del punto del mapa.

    Returns:
        FoliumMap: Mapa a imprimir.
    """
    with open(CORDS, "r", encoding="utf-8") as file:
        dict_cords = json.load(file)

    cords = dict_cords[str(index).zfill(2)]["coordenadas"]

    m = folium.Map(location=cords, zoom_start=13)
    folium.Marker(
        location=cords,
        popup=choice,
        tooltip="Clic para ver",
        icon=folium.Icon(color=color, icon="info-sign"),
    ).add_to(m)
    return m
