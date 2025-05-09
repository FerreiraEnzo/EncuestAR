import streamlit as st
from src.rango_fechas import desdeHasta
from src.constants import INDIVIDUAL_FILE, FILE_DIRECTORY
from src.merge import UnirArchivos, diferenciarArch
from src.verificador import evaluar

# hace el merge de los archivos y calcula el rango de INDIVIDUALES, se supone que no hay inconsistencias por parte de los datos de individuos y hogares.
st.session_state.individual = diferenciarArch(FILE_DIRECTORY, "usu_individual")
UnirArchivos(st.session_state.individual, INDIVIDUAL_FILE)
if evaluar(INDIVIDUAL_FILE):
    st.session_state.desde, st.session_state.hasta = desdeHasta(INDIVIDUAL_FILE)

    st.title("Carga de Datos.")
    st.divider()
    st.write(
        f"El sistema contiene información desde {st.session_state.desde} hasta el {st.session_state.hasta}."
    )
else:
    st.write("Algo salio mal :(")

if st.button("Recargar dato."):
    st.rerun()  # Fuerza la recarga para mostrar los datos actualizados
