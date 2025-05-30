import streamlit as st
import pandas as pd
from src.constants import HOGAR_FILE
from src.verificador import evaluar
from src.funciones_pag_4 import cuantos_años, hogares_entrevistados

st.title("Características de la vivienda")
st.divider()

if not evaluar(HOGAR_FILE):
    st.warning(
        "Los datos no estan bien cargados, porfavor asegurese de que todo esta en orden e intentelo nuevamente."
    )

else:
    df_hogares = pd.read_csv(HOGAR_FILE, delimiter=";", low_memory=False)

    choice = st.selectbox("Seleccione un año.", cuantos_años(df_hogares))

    st.write(
        f"La cantidad de viviendas incluidas en esta encuesta son: {hogares_entrevistados(choice,df_hogares)}"
    )
