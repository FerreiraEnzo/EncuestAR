import streamlit as st
import pandas as pd
from src.constants import HOGAR_FILE
from src.verificador import evaluar

st.title("Características de la vivienda")
st.divider()

if not evaluar(HOGAR_FILE):
    st.warning(
        "Los datos no estan bien cargados, porfavor asegurese de que todo esta en orden e intentelo nuevamente."
    )

else:
    df_hogares = pd.read_csv(HOGAR_FILE, delimiter=";")

    choice = st.selectbox(
        "Seleccione un año.", sorted(df_hogares["ANO4"].unique().tolist()) + ["Todos"]
    )

    if choice != "Todos":
        df_filtrado = df_hogares[df_hogares["ANO4"] == choice]
    else:
        df_filtrado = df_hogares
    cuantos = df_filtrado["PONDERA"].sum()

    st.write(f"La cantidad de viviendas incluidas en esta encuesta son: {cuantos}")
