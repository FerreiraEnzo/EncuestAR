from constants import HABITANTES, AMBIENTES, CH06, NIVEL_ED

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
    v4 = 48
    valor = "no aplica"
    if int(fila[v4] >= 5 and int(fila[v4] <= 7)):
        valor = "material precario"
    elif int(fila[v4] >= 1 and int(fila[v4] <= 4)):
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
