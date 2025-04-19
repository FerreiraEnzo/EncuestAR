def traducir_universitario(fila):
    ch06 = 14
    NIVEL_ED = 27
    valor = 2
    if int(fila[ch06]) >= 18:
        if int(fila[NIVEL_ED]) == 6:
            valor = 1
        else:
            valor = 0
    return valor