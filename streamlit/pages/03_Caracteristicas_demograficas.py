from src.graficos_pag_3 import (
    grafico_mediana_y_media_edad,
    grafico_edad_promedio_x_aglomerado,
    grafico_distribucion_poblacion,
    graficar_dependencia_demografica,
)
from src.funciones_pag_3 import (
    calcular_dependencia_demografica,
    obtener_aglomerados,
)
from src.funciones_pag_5 import obtener_periodos_disponibles
from src.verificador import evaluar

import streamlit as st
import pandas as pd
from src.constants import INDIVIDUAL_FILE

st.title("Características Demográficas")
st.markdown(
    "*En esta sección se visualizará información relacionada a la características demográficas de la población argentina según la EPH.*"
)
st.divider()

if not evaluar(INDIVIDUAL_FILE):
    st.warning(
        "Los datos no estan bien cargados, porfavor asegurese de que todo esta en orden e intentelo nuevamente."
    )

else:

    tabs = st.tabs(
        [
            "Edad promedio por aglomerado",
            "Edad media y mediana",
            "Distribución de la población",
            "Dependencia Demográfica",
        ]
    )

    with tabs[0]:
        # Cargar el gráfico de promedio de edad por aglomerado (inciso 1.3.2)
        st.markdown("### Edad promedio por aglomerado")
        st.markdown(
            f"El siguiente gráfico muestra los 32 aglomerados de Argentina, "
            f"junto con la edad promedio para un período determinado."
        )

        grafico_edad, año, trimestre = grafico_edad_promedio_x_aglomerado(
            INDIVIDUAL_FILE
        )
        st.markdown(f"Período: {trimestre}° trimestre de {año}")
        st.pyplot(grafico_edad)
        st.write("Referencia de códigos de aglomerado: ")
        aglomerados = obtener_aglomerados()
        df_aglomerados = pd.DataFrame(
            aglomerados.items(), columns=["Código", "Aglomerado"]
        )
        st.table(df_aglomerados)

    with tabs[1]:
        # Cargar el gráfico de edad media y mediana
        st.subheader("Edad media y mediana")
        st.write(
            "Este gráfico muestra la edad media y la mediana de los individuos por periodo (año - trimestre)."
        )
        grafico = grafico_mediana_y_media_edad(INDIVIDUAL_FILE)
        st.pyplot(grafico, clear_figure=True)

    with tabs[2]:
        # Grafico de la distribucion de la poblacion
        st.subheader("Distribución de la población")
        st.write(
            "Este grafico muestra la distribucion de la poblacion por grupos de edad y sexo"
        )
        anio_trimestres_dict = obtener_periodos_disponibles(INDIVIDUAL_FILE)

        if anio_trimestres_dict:
            anios = sorted(anio_trimestres_dict.keys())
            anio = st.number_input(
                    "Ingrese un año.", min_value=min(anios), max_value=max(anios), value=min(anios)
            )
            trimestre = st.selectbox("Seleccione un trimestre.", [1, 2, 3, 4],)
            if trimestre in anio_trimestres_dict[anio]:
                figura = grafico_distribucion_poblacion(INDIVIDUAL_FILE, anio, trimestre)
                st.pyplot(figura)
            else:
                st.warning(f"No hay datos disponibles para el {trimestre}° trimestre de {anio}.")
        else:
            st.warning("No hay datos disponibles para mostrar.")

    with tabs[3]:
        st.subheader("Dependencia Demográfica")
        st.write(
            "Este grafico muestra la dependencia demográfica y su evolución del aglomerado elegido"
        )

        # Obtengo diccionario de aglomerados
        aglomerado_cod_nombre = obtener_aglomerados()

        # Lista de nombres para mostrar en el selectbox
        lista_nombres = list(aglomerado_cod_nombre.values())

        nombre_aglomerado = st.selectbox("Seleccione un aglomerado", lista_nombres)

        # Obtengo el código correspondiente al aglomerado elegido por el usuario
        indice_seleccionado = lista_nombres.index(nombre_aglomerado)
        cod_aglomerado = list(aglomerado_cod_nombre.keys())[indice_seleccionado]

        # Proceso los datos
        resultado = calcular_dependencia_demografica(INDIVIDUAL_FILE, cod_aglomerado)

        # Grafico y muestro el resultado
        fig = graficar_dependencia_demografica(resultado)
        st.pyplot(fig)
