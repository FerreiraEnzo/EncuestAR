import streamlit as st
from src.rango_fechas import desdeHasta
from src.constants import INDIVIDUAL_FILE, FILE_DIRECTORY, HOGAR_FILE
from src.merge import UnirArchivos, diferenciarArch

try:
    # hace el merge de los archivos y calcula el rango de INDIVIDUALES
    st.session_state.individual = diferenciarArch(FILE_DIRECTORY, "usu_individual")
    UnirArchivos(st.session_state.individual, INDIVIDUAL_FILE)
    st.session_state.desde, st.session_state.hasta = desdeHasta(INDIVIDUAL_FILE)

    # lo mismo pero con HOGARES
    st.session_state.hogar = diferenciarArch(FILE_DIRECTORY, "usu_hogar")
    UnirArchivos(st.session_state.hogar, HOGAR_FILE)
    st.session_state.desdeH, st.session_state.hastaH = desdeHasta(HOGAR_FILE)

    # setea desde y hasta dependiendo si son mayores o menores a las variables de hogares
    st.session_state.desde = (
        st.session_state.desde
        if st.session_state.desde < st.session_state.desdeH
        else st.session_state.desdeH
    )
    st.session_state.hasta = (
        st.session_state.hasta
        if st.session_state.hasta > st.session_state.hastaH
        else st.session_state.hastaH
    )
    st.title("Carga de Datos.")
    st.divider()
    st.write(
        f"El sistema contiene información desde {st.session_state.desde} hasta el {st.session_state.hasta}."
    )
except FileNotFoundError:
    st.write("No existe tal ruta.")


if st.button("Recargar dato."):
    st.rerun()  # Fuerza la recarga para mostrar los datos actualizados
