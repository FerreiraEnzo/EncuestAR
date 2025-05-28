from src.graficos_caracteristicas_demograficas import (
    grafico_mediana_y_media_edad,
    grafico_edad_promedio_x_aglomerado,
    grafico_distribucion_poblacion
)
from src.funciones_de_caract_demograficas import (
    año_trim_validos
)
import streamlit as st
from src.constants import INDIVIDUAL_FILE

st.title("Características Demográficas")
st.divider()

# Cargar el gráfico de promedio de edad por aglomerado (inciso 1.3.2)
st.markdown("### Edad promedio por aglomerado")
st.markdown(
    f"El siguiente gráfico muestra los 32 aglomerados de Argentina, "
    f"junto con la edad promedio para un período determinado."
)

grafico_edad, año, trimestre = grafico_edad_promedio_x_aglomerado(INDIVIDUAL_FILE)
st.markdown(f"Período: {trimestre}° trimestre de {año}")
st.pyplot(grafico_edad)

# Cargar el gráfico de edad media y mediana
st.write("Este gráfico muestra la edad media y la mediana de los individuos por periodo (año - trimestre).")
grafico = grafico_mediana_y_media_edad(INDIVIDUAL_FILE)
st.pyplot(grafico, clear_figure=True)

st.divider()
# Grafico de la distribucion de la poblacion
st.subheader("Distribución de la población")
st.write("Este grafico muestra la distribucion de la poblacion por grupos de edad y sexo")
años, trimestres = año_trim_validos(INDIVIDUAL_FILE)

if años and trimestres:
    año = st.number_input("Ingrese un año.", min_value=min(años), max_value=max(años), value=min(años))
    trimestre = st.selectbox("Seleccione un trimestre.",sorted(trimestres))
    figura = grafico_distribucion_poblacion(INDIVIDUAL_FILE, año, trimestre)
    st.pyplot(figura)
else:
    st.warning("No hay datos disponibles para mostrar.")
