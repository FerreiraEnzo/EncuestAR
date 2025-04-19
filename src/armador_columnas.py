import csv
import os
from traductores import traducir_ch04, traducir_nivel_educacion, traducir_condicion_laboral, traducir_universitario, traducir_tipo_hogar, traducir_material_techumbre, traducir_densidad_hogar, traducir_condicion_habitabilidad

def armar_columnas():
    archivo_original = 'archCombinado.txt'
    archivo_temp = 'temp.txt'

    with open(archivo_original, 'r', newline='', encoding='utf-8') as f_in, open(archivo_temp, 'w', newline='', encoding='utf-8') as f_out:
        reader = csv.reader(f_in, delimiter=';')
        writer = csv.writer(f_out, delimiter=';')
        encabezado = next(reader)
        encabezado.extend(['CH04_str', 'NIVEL_ED_str', 'CONDICION_LABORAL', 'UNIVERSITARIO', 'TIPO_HOGAR', 'MATERIAL_TECHUMBRE', 'DENSIDAD_HOGAR', 'CONDICION_DE_HABITABILIDAD']) # agrega las nuevas columnas
        writer.writerow(encabezado)
        for fila in reader:
            fila.extend([traducir_ch04(fila), traducir_nivel_educacion(fila), traducir_condicion_laboral(fila), traducir_universitario(fila), traducir_tipo_hogar(fila), traducir_material_techumbre(fila), traducir_densidad_hogar(fila), traducir_condicion_habitabilidad(fila)]) # se agregan los datos de las nuevas columnas
            writer.writerow(fila)
    os.replace(archivo_temp, archivo_original)