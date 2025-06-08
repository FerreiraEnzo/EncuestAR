def contar_por_nivel_educativo(df_filtrado):
    """Crea una serie con los valores unicos del nivel y cuantas personas lo alcanzaron.

    Args:
        df_filtrado (Pandas.DataFrame): dataframe con la informacion del csv.

    Returns:                                                              _____________________________
        Pandas.Series: retorna una serie con la siguiente estructura----> |nivel: cantidad de personas|
                                                                          |___________________________|
    """

    conteo = df_filtrado["NIVEL_ED"].value_counts()

    nivel_dict = {
        1: "Primario incompleto",
        2: "Primario completo",
        3: "Secundario incompleto",
        4: "Secundario completo",
        5: "Superior universitario incompleto",
        6: "Superior universitario completo",
        7: "Sin instruccion",
        9: "Ns/Nr",
    }

    # Reemplazar claves por descripciones
    conteo.index = conteo.index.map(nivel_dict)

    return conteo
