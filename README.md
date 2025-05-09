# Trabajo Integrador - Seminario de Python - GRUPO 03

## Participantes

- Ferrante Gallo, Delfina
- Ferreira Santos, Enzo
- Ferreyra, Santiago
- Galian, Cristian Emmanuel
- Juarez, Santiago Ian

## Descripción del Proyecto

Este proyecto consiste en el **análisis**, **limpieza** y **consulta** de una base de datos real proporcionada por el **INDEC** (Instituto Nacional de Estadística y Censos de la República Argentina). Los datos procesados corresponden a **dos conjuntos de archivos**:

- **Archivos de individuos**
- **Archivos de hogares**

## 📂 Requisitos de los Datos

- Los archivos de datos deben descargarse desde el sitio oficial del INDEC:

  > [https://www.indec.gob.ar/indec/web/Institucional-Indec-BasesDeDatos](https://www.indec.gob.ar/indec/web/Institucional-Indec-BasesDeDatos)

- **No se debe modificar el nombre original de los archivos descargados**, ya que el sistema depende de los nombres para su correcto funcionamiento.

- **Introducir cada PAR de archivos**, se considera que la carpeta `./files` no tiene inconsistencias en los datos de `Individuos` y `Hogares`.

- **Compatibilidad**: El sistema **no es compatible** con los archivos correspondientes al **4to trimestre del año 2024**, debido a cambios en las columnas y estructura de los datos.

- Los archivos descargados deben ser ubicados en la carpeta:

  > `./files`

## Ejecución del Proyecto

1. Instalar las dependencias necesarias:

   ```bash
   pip install -r requirements.txt
   ```

## ⚠️ Aclaraciones importantes sobre la estructura del proyecto

- En el módulo de **merge** (donde se combinan los archivos), es **obligatorio** que las importaciones de `constants` se hagan usando **import relativo**:

  ```python
  from .constants import FILE_DIRECTORY, DEFAULT_OUT, INDIVIDUAL_FILE, HOGAR_FILE
  ```

* En caso de que la pagina no funcione correctamente con este comando:
  streamlit run streamlit/Inicio.py
* Deberia hacerlo con este:
  py -m streamlit run streamlit/Inicio.py
  > ❗ Esto es necesario para que la aplicación funcione correctamente en Streamlit, debido a cómo maneja los módulos y rutas.

  en caso de que la pagina no funcione correctamente con este comando:
    streamlit run streamlit/Inicio.py 
  deberia hacerlo con este:
    py -m streamlit run streamlit/Inicio.py


---

## Algunas aclaraciones - Sección A

### Criterios para la columna `CONDICION_DE_HABITABILIDAD` (inciso 10)

Para evaluar la habitabilidad de las viviendas se creó una nueva columna llamada CONDICION_DE_HABITABILIDAD, la cual clasifica las viviendas en cuatro categorías:

- **Insuficiente**
- **Regular**
- **Saludable**
- **Buena**

Se utilizaron cinco columnas clave, cuyos valores son 1, 2 (y en algunos casos 3):

- `IV6`: disponibilidad de agua
- `IV7`: origen del agua
- `IV8`: presencia de baño/letrina
- `IV9`: ubicación del baño/letrina
- `IV10`: tipo de baño

#### Reglas de clasificación

- **Buena**

  - `IV6 = 1`
  - `IV7 = 1`
  - `IV8 = 1`
  - `IV9 = 1`
  - `IV10 = 1`

- **Saludable**

  - `IV6 ∈ [1, 2]`
  - `IV7 ∈ [1, 2]`
  - `IV8 = 1`
  - `IV9 ∈ [1, 2]`
  - `IV10 ∈ [1, 2]`

- **Regular**

  - `IV6 ∈ [2, 3]`
  - `IV7 = 2`
  - `IV8 = 1`
  - `IV9 ∈ [2, 3]`
  - `IV10 = 3`

- **Insuficiente**

  - `IV6 = 3`
  - `IV7 = 3`
  - `IV8 = 2`

---

## 🛠️ Herramientas utilizadas

- **Python >= 3.9** (desarrollado con Python 3.12.9)
- **Jupyter Notebook**
- **Streamlit**

---
