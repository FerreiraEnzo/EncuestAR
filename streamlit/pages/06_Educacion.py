import streamlit as st
from src.verificador import evaluar
from src.constants import INDIVIDUAL_FILE
import pandas as pd
from src.funciones_pag_4 import cuantos_años
import matplotlib.pyplot as plt
from src.funciones_pag_6 import contar_por_nivel_educativo
from src.graficos_pag_6 import grafico_nivel_ed

st.title("Educacion")
st.divider()
st.markdown(
    "*En esta sección se visualizará información relacionada al nivel de educación alcanzado por la población argentina según la EPH.*"
)

if not evaluar(INDIVIDUAL_FILE):
    st.warning(
        "Los datos no están bien cargados, por favor asegúrese de que todo está en orden e intentelo nuevamente."
    )
else:
    df_individuos = pd.read_csv(INDIVIDUAL_FILE, delimiter=";")

    tabs = st.tabs(
        [
            "Maximo nivel educativo alcanzado",
            "Nivel educativo comun",
            "Top 5 aglomerados con estudios univ/sup",
            "Capaces e incapaces de leer y escribir",
        ]
    )

    with tabs[0]:
        st.write(
            "En esta seccion se muesta en forma de grafico la cantidad de personas segun su maximo nivel educativo alcanzado en base a un año elegido."
        )

        choice = st.selectbox("Seleccione un año.", cuantos_años(df_individuos))

        if choice != "Todos":
            df_filtrado = df_individuos[df_individuos["ANO4"] == int(choice)]
            conteo = contar_por_nivel_educativo(df_filtrado)
        else:
            conteo = contar_por_nivel_educativo(df_individuos)
        st.pyplot(grafico_nivel_ed(conteo, choice))
