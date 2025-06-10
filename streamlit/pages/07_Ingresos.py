import streamlit as st
from src.constants import HOGAR_FILE, CANASTA_FILE
from src.verificador import evaluar
from src.funciones_pag_5 import obtener_periodos_disponibles
import pandas as pd

st.title("Ingresos")
st.divider()
st.markdown("*En esta sección se visualizará información relacionada a los ingresos de la población argentina según la EPH.*")

if not evaluar(HOGAR_FILE):
    st.warning(
        "Los datos no están bien cargados, por favor asegúrese de que todo está en orden e intentelo nuevamente."
    )
else:
    periodos_disponibles = obtener_periodos_disponibles(HOGAR_FILE)
    años = sorted(periodos_disponibles.keys())
    año_seleccionado = st.selectbox("Año", años)
    trimestres = periodos_disponibles[año_seleccionado]
    trimestre_seleccionado = st.selectbox("Trimestre", trimestres)

    df_hogares = pd.read_csv(HOGAR_FILE, sep=";", low_memory=False)
    df_canasta = pd.read_csv(CANASTA_FILE, sep=",", low_memory=False)

    df_filtrado = df_hogares[
        (df_hogares["ANO4"] == int(año_seleccionado)) & 
        (df_hogares["TRIMESTRE"] == int(trimestre_seleccionado)) & 
        (df_hogares["IX_TOT"] == 4)
    ]

    trimestre_meses = {
        1: [1, 2, 3],
        2: [4, 5, 6],
        3: [7, 8, 9],
        4: [10, 11, 12]
    }

    # crear columnas con año y mes
    df_canasta["indice_tiempo"] = pd.to_datetime(df_canasta["indice_tiempo"])
    df_canasta["Año"] = df_canasta["indice_tiempo"].dt.year
    df_canasta["Mes"] = df_canasta["indice_tiempo"].dt.month

    meses = trimestre_meses[int(trimestre_seleccionado)]

    df_canasta_filtrado = df_canasta[
        (df_canasta["Año"] == int(año_seleccionado)) & 
        (df_canasta["Mes"].isin(meses))
    ]

    #promedio de la canasta basica para todos los meses del trimestre
    canasta_promedio = df_canasta_filtrado.drop(columns=["indice_tiempo", "Año", "Mes"]).mean()

    # Calcular el ingreso total del hogar
    total_hogares = df_filtrado["PONDERA"].sum()
    pobres = df_filtrado.loc[df_filtrado["ITF"] < canasta_promedio["linea_pobreza"], "PONDERA"].sum()
    indigentes = df_filtrado.loc[df_filtrado["ITF"] < canasta_promedio["linea_indigencia"], "PONDERA"].sum()

    # Calcular los porcentajes
    porcentaje_pobres = (pobres / total_hogares) * 100 if total_hogares > 0 else 0
    porcentaje_indigentes = (indigentes / total_hogares) * 100 if total_hogares > 0 else 0

    # Mostrar los resultados
    st.subheader(f"Resultados para {año_seleccionado} - Trimestre {trimestre_seleccionado}")
    st.write(f"Total de hogares: {total_hogares:.2f}")
    st.write(f"Porcentaje de hogares pobres: {porcentaje_pobres:.2f}%")
    st.write(f"Porcentaje de hogares indigentes: {porcentaje_indigentes:.2f}%")