import streamlit as st
import pandas as pd
from src.constants import HOGAR_FILE
from src.verificador import evaluar
from src.funciones_pag_4 import cuantos_años, hogares_entrevistados, material_predominante_pisos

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

st.divider()

# Calculo material predominante de los pisos por aglomerado (inciso 1.4.3)
df_materiales_aglomerado = material_predominante_pisos(HOGAR_FILE, choice)

st.subheader("Material predominante en pisos interiores por aglomerado")
st.table(df_materiales_aglomerado.reset_index(drop=True))
