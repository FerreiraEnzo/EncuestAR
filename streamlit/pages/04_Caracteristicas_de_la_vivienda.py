import streamlit as st
import pandas as pd
from src.constants import HOGAR_FILE
from src.verificador import evaluar
from src.funciones_pag_4 import cuantos_años, hogares_entrevistados, material_predominante_pisos
from src.graficos_pag_4 import grafico_hogar_con_baño_en_la_vivienda
from src.funciones_pag_3 import obtener_aglomerados

st.title("Características de la vivienda")
st.divider()

tabs = st.tabs(["cantidad total de viviendas", "tipos de viviendas", "material de pisos", "baño en el hogar", "regimen de tenencia", "villas de emergencia", "condicion de habitabilidad"])

if not evaluar(HOGAR_FILE):
    st.warning(
        "Los datos no estan bien cargados, porfavor asegurese de que todo esta en orden e intentelo nuevamente."
    )

else:
    df_hogares = pd.read_csv(HOGAR_FILE, delimiter=";", low_memory=False)

    choice = st.selectbox("Seleccione un año.", cuantos_años(df_hogares))
    if choice != "Todos":
        df_hogares = df_hogares[df_hogares["ANO4"] == int(choice)]
    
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
        #calculo de baño en el hogar (inciso 1.4.4)
        st.subheader("Proporción de hogares con baño dentro de la vivienda por aglomerado")
        grafico = grafico_hogar_con_baño_en_la_vivienda(df_hogares)
        st.pyplot(grafico)
        aglomerados = obtener_aglomerados()
        df_aglomerados = pd.DataFrame(aglomerados.items(), columns=["Código", "Aglomerado"])
        st.table(df_aglomerados)