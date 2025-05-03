import streamlit as st
from src.constants import PAGES_DIRECTORY
from pathlib import Path

st.title("EncuestAR.")
st.divider()
st.write(
    "Esta pagina recopila y procesa informacion de la EPH (Encuesta permanente de hogares), relaizada por el INDEC (Instituto Nacional de Estadistica y Censos) y las DPE "
    "(Direcciones Provinciales de estadistica). Estas mismas son encuestas relizadas a los habitantes de nuestro pais  Con el fin de conocer sobre las caracteristicas "
    "socioeconomicas de la poblacion."
)
st.divider()
st.write("-Podras encontrar: ")
st.page_link(
    PAGES_DIRECTORY / "02_Carga_de_datos.py", label="Carga de Datos.", icon="📲"
)
st.page_link(
    PAGES_DIRECTORY / "03_Busqueda_por_tema.py", label="Busqueda por tema.", icon="📚"
)
st.page_link(PAGES_DIRECTORY / "04_Visualizacion.py", label="Visualizacion.", icon="🕶")
