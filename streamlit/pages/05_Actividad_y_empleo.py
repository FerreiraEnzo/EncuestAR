import streamlit as st
import pandas as pd
import json
from src.constants import CORDS
from pathlib import Path
from src.verificador import evaluar
from src.constants import INDIVIDUAL_FILE
from src.funciones_pag_3 import obtener_aglomerados
from src.graficos_pag_5 import grafico_tasa_de_desempleo

st.title("Actividad y empleo")
st.divider()


if not evaluar(INDIVIDUAL_FILE):
    st.warning(
        "Los datos no estan bien cargados, porfavor asegurese de que todo esta en orden e intentelo nuevamente."
    )
else:
    tabs = st.tabs(["personas desocupadas", "tasa de desempleo", "tasa de empleo", "personas ocupadas", "mapa tasa de empleo y desempleo"])

    with tabs[1]:

        st.subheader("Tasa de desempleo por aglomerado")

        df = pd.read_csv(INDIVIDUAL_FILE, sep=";")

        # Obtengo diccionario de aglomerados
        aglomerado_cod_nombre = obtener_aglomerados()
        aglomerado_cod_nombre[0] = "nivel pais"

        # Lista de nombres para mostrar en el selectbox
        lista_nombres = list(aglomerado_cod_nombre.values())

        nombre_aglomerado = st.selectbox("Seleccione un aglomerado", lista_nombres)

        # Obtengo el código correspondiente al aglomerado elegido por el usuario
        indice_seleccionado = lista_nombres.index(nombre_aglomerado)
        cod_aglomerado = list(aglomerado_cod_nombre.keys())[indice_seleccionado]

        grafico = grafico_tasa_de_desempleo(df, cod_aglomerado)
        st.pyplot(grafico)

