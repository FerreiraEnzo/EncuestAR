from src.graficos_caracteristicas_demograficas import grafico_mediana_y_media_edad
import streamlit as st
from src.constants import INDIVIDUAL_FILE

st.title("Características Demográficas")
st.divider()
# Cargar el gráfico de edad media y mediana
st.write("Este gráfico muestra la edad media y la mediana de los individuos por periodo (año - trimestre).")
grafico = grafico_mediana_y_media_edad(INDIVIDUAL_FILE)
st.pyplot(grafico, clear_figure=True)