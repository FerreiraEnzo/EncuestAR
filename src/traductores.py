from constants import HABITANTES, AMBIENTES, CH06, NIVEL_ED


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
    elif int(fila[v4] >=1 and int(fila[v4] <= 4)):
        valor = "material durable"
    return valor


def traducir_tipo_hogar(row):
    if row[HABITANTES] == "1":
        return "Unipersonal"
    elif row[HABITANTES] in ["2", "3", "4"]:
        return "Nuclear"
    else:
        return "Extendido"


def traducir_densidad_hogar(row):
    if row[AMBIENTES] != "0":
        cant = int(row[HABITANTES]) / int(row[AMBIENTES])
    else:
        cant = int(row[HABITANTES])
    if cant < 1:
        return "Bajo"
    elif (cant >= 1) and (cant <= 2):
        return "Medio"
    else:
        return "Alto"
