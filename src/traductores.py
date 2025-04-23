from constants import HABITANTES, AMBIENTES, CH06, NIVEL_ED, V4, ESTADO, CAT_OCUP, CH04, IV6, IV7, IV8, IV9, IV10

def traducir_nivel_educacion(fila):
    valor = int(fila[NIVEL_ED])
    descripciones = {
        1: "Primario incompleto",
        2: "Primario completo",
        3: "Secundario incompleto",
        4: "Secundario completo",
        5: "Superior o Universitario",
        6: "Superior o Universitario",
        7: "Sin informacion",
        9: "Sin informacion"
    }
    resultado = descripciones[valor]
    return resultado

def traducir_universitario(fila):
    valor = 2
    if int(fila[CH06]) >= 18:
        if int(fila[NIVEL_ED]) == 6:
            valor = 1
        else:
            valor = 0
    return valor


def traducir_material_techumbre(fila):
    valor = "no aplica"
    if int(fila[V4] >= 5 and int(fila[V4] <= 7)):
        valor = "material precario"
    elif int(fila[V4] >= 1 and int(fila[V4] <= 4)):
        valor = "material durable"
    return valor


def traducir_tipo_hogar(row):
    if row[HABITANTES] == "1":
        tipo = "Unipersonal"
    elif row[HABITANTES] in ["2", "3", "4"]:
        tipo = "Nuclear"
    else:
        tipo = "Extendido"
    return tipo


def traducir_densidad_hogar(row):
    if row[AMBIENTES] != "0":
        cant = int(row[HABITANTES]) / int(row[AMBIENTES])
    else:
        cant = int(row[HABITANTES])
    if cant < 1:
        densidad = "Bajo"
    elif (cant >= 1) and (cant <= 2):
        densidad = "Medio"
    else:
        densidad = "Alto"
    return densidad

def traducir_condicion_laboral(fila):
    
    estado = int(fila[ESTADO])
    cat_ocup = int(fila[CAT_OCUP])
    
    match estado:
        case 1:
            if(cat_ocup in [1,2]):
                valor = "Ocupado autónomo"
            elif cat_ocup in [3,4,9]:
                valor = "Ocupado dependiente"
        case 2:
            valor = "Desocupado"
        case 3:
            valor = "Inactivo"
        case 4:
            valor = "Fuera de categoria/sin informacion"
    return valor

def traducir_ch04(fila):
    return "Masculino" if int(fila[CH04]) == 1 else "Femenino"

def traducir_condicion_habitabilidad(fila):
    agua = int(fila[IV6])
    origen_agua = int(fila[IV7])
    tiene_baño = int(fila[IV8])
    ubic_baño = int(fila[IV9])
    tipo_baño = int(fila[IV10])

    # Evaluacion de condiciones de habitabilidad: se definen variables booleanas para cada nivel
    condicion_buena = (
        agua == 1
        and origen_agua == 1
        and tiene_baño == 1
        and ubic_baño == 1
        and tipo_baño == 1
        )
    
    condicion_saludable = (
        agua in [1, 2] 
        and origen_agua in [1, 2] 
        and tiene_baño == 1
        and ubic_baño in [1, 2]
        and tipo_baño in [1, 2]
        )
    
    condicion_regular = (
        agua in [2, 3]
        and origen_agua == 2
        and tiene_baño == 1
        and ubic_baño in [2, 3]
        and tipo_baño == 3
        )
    
    condicion_insuficiente = (
        tiene_baño == 2
        or (agua == 3 and origen_agua == 3)
        )
    
    if condicion_insuficiente:
        resultado = "Insuficiente"
    elif condicion_regular:
        resultado = "Regular"
    elif condicion_saludable:
        resultado = "Saludable"
    else:
        resultado = "Buena"
    
    return resultado
