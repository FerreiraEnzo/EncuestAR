import streamlit as st
import pandas as pd
from src.constants import HOGAR_FILE
from src.verificador import evaluar
from src.funciones_pag_4 import (
    cuantos_años,
    hogares_entrevistados,
    material_predominante_pisos,
    cond_de_habitabilidad,
)
from src.graficos_pag_4 import grafico_hogar_con_baño_en_la_vivienda
from src.funciones_pag_3 import obtener_aglomerados

st.title("Características de la vivienda")
st.markdown(
    "*En esta sección se visualizará información relacionada a las características de las viviendas de la población argentina según la EPH.*"
)
st.divider()


if not evaluar(HOGAR_FILE):
    st.warning(
        "Los datos no estan bien cargados, porfavor asegurese de que todo esta en orden e intentelo nuevamente."
    )

else:
    df_hogares = pd.read_csv(HOGAR_FILE, delimiter=";", low_memory=False)

    choice = st.selectbox("Seleccione un año.", cuantos_años(df_hogares))
    if choice != "Todos":
        df_hogares = df_hogares[df_hogares["ANO4"] == int(choice)]

    tabs = st.tabs(
        [
            "Cantidad total de viviendas",
            "Tipos de viviendas",
            "Material de pisos",
            "Baño en el hogar",
            "Regimen de tenencia",
            "Villas de emergencia",
            "Condicion de habitabilidad",
        ]
    )
    with tabs[0]:
        st.write(
            f"La cantidad de viviendas incluidas en esta encuesta son: {hogares_entrevistados(df_hogares)}"
        )

    with tabs[2]:
        # Calculo material predominante de los pisos por aglomerado (inciso 1.4.3)
        df_materiales_aglomerado = material_predominante_pisos(df_hogares)

        st.subheader("Material predominante en pisos interiores por aglomerado")
        st.table(df_materiales_aglomerado.reset_index(drop=True))

    with tabs[3]:
        # calculo de baño en el hogar (inciso 1.4.4)
        st.subheader(
            "Proporción de hogares con baño dentro de la vivienda por aglomerado"
        )
        grafico = grafico_hogar_con_baño_en_la_vivienda(df_hogares)
        st.pyplot(grafico)
        aglomerados = obtener_aglomerados()
        df_aglomerados = pd.DataFrame(
            aglomerados.items(), columns=["Código", "Aglomerado"]
        )
        st.table(df_aglomerados)

    with tabs[6]:
        # porcentaje de viviendas por condicion de habitabilidad
        st.subheader('Porcentaje de viviendas por la condicion de "Habitabilidad"')
        tabla = cond_de_habitabilidad(df_hogares)
        st.table(tabla)

        st.download_button(
            label="Exportar a CSV.",
            data=tabla.to_csv(),
            file_name="porcentaje_x_cond.csv",
        )
