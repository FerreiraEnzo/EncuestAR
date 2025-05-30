import streamlit as st
from src.rango_fechas import desde_hasta, consistencia_de_datos, carga_de_datos

st.title("Carga de Datos.")
st.divider()
comprobar = consistencia_de_datos()
if comprobar[0]:
    if len(comprobar[1]) == 0:
        st.warning("Carpeta vacia.")
    else:
        st.write("Consistencia de datos exitosa.")
        desde, hasta = desde_hasta(comprobar[1])
        st.write(f"El sistema contiene información desde {desde} hasta el {hasta}.")
        carga_de_datos()

else:
    for hogares in comprobar[1]:
        st.write(
            f"Faltan datos del año 20{hogares[2:]}, trimestre {hogares[1]}. \n -Archivo: usu_hogar_{hogares}"
        )
    for individuos in comprobar[2]:
        st.write(
            f"Faltan datos del año 20{individuos[2:]}, trimestre {individuos[1]}. \n -Archivo: usu_individual_{individuos}"
        )

if st.button("Recargar dato."):
    st.rerun()  # Fuerza la recarga para mostrar los datos actualizados
