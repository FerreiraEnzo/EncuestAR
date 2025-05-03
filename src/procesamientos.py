import csv
from constants import (
    CH12,
    AGLOMERADO_HOGAR,
    AGLOMERADO_INDIVIDUO,
    TOTALVIVIENDAS,
    VIVIENDASPROPIAS,
    OCUPSINBAÑO,
    PONDERA_HOGAR,
    PONDERA_INDIVIDUO,
    II7,
    HOGAR_FILE,
    BAÑO,
    HABITANTES,
    INDIVIDUAL_FILE,
    NUM_AÑO,
    TRIMESTRE,
    ESTADO,
    EDAD_INDIV,
    CH09,
    CH15,
    CH12,
    NIVEL_ED,
    CODUSU,
    NRO_HOGAR,
    REGION,
    CH06,
    NIVEL_ED,
    CAT_INAC,
    COND_HABITABILIDAD
)

def procesar1():
    """Esta funcion procesa el dataset de individuos y determina año a año el porcentaje de personas mayores a 6 años
    que saben y no saben leer y escribir, tomando solo el último trimestre disponible de cada año.
    """
    personas_por_periodo = {}

    try:
        with open(INDIVIDUAL_FILE, 'r', newline='', encoding='utf-8') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            try:
                next(reader)  # Omitir la cabecera
                for fila in reader:
                    año = int(fila[NUM_AÑO])
                    trim = int(fila[TRIMESTRE])
                    edad = int(fila[EDAD_INDIV])
                    alfabetizado = int(fila[CH09])
                    pondera = float(fila[PONDERA_INDIVIDUO])

                    if edad > 6:
                        clave = (año, trim)
                        if clave not in personas_por_periodo:
                            personas_por_periodo[clave] = {"saben": 0, "no_saben": 0}
                        
                        if alfabetizado == 1:
                            personas_por_periodo[clave]["saben"] += pondera
                        elif alfabetizado == 2:
                            personas_por_periodo[clave]["no_saben"] += pondera

                # Reorganizo para quedarme solo con el último trimestre por año
                ultimos_trim = {}
                for (año, trim), datos in personas_por_periodo.items():
                    if año not in ultimos_trim or trim > ultimos_trim[año][0]:
                        ultimos_trim[año] = (trim, datos)

                # Muestro resultados
                for año in sorted(ultimos_trim.keys()):
                    trim, datos = ultimos_trim[año]
                    saben = datos["saben"]
                    no_saben = datos["no_saben"]
                    total = saben + no_saben

                  
                    porcentaje_saben = (saben / total) * 100
                    porcentaje_no_saben = (no_saben / total) * 100
                    print(f"Año {año} (Trimestre {trim}):")
                    print(f"  Porcentaje que sabe leer y escribir: {porcentaje_saben:.2f}%")
                    print(f"  Porcentaje que NO sabe leer y escribir: {porcentaje_no_saben:.2f}%")
        
            except StopIteration:
                print("El archivo está vacío.")
    except FileNotFoundError:
        print("No se encontró el archivo. Verifica la ruta.")
    except PermissionError:
        print("No tienes permisos para leer este archivo. Verifica los permisos.")

def procesar2(año_ingresado, trim_ingresado):
    """ Esta funcion procesa el dataset de individuos, recibe un año y un trimestre ingresado 
        por el usuario y calcula el porcentaje de personas no nacidas en Argentina
        que hayan cursado nivel universitario o superior en dicho año y trimestre.

        Args: 
            año_ingresado: año elegido por el usuario.
            trim_ingresado: trimestre elegido por el usuario.
    """
    import csv

    total = 0
    superior = 0

    try:
        with open(INDIVIDUAL_FILE, 'r', newline='', encoding='utf-8') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            try:
                next(reader) 
                for fila in reader:
                    año = int(fila[NUM_AÑO])
                    trim = int(fila[TRIMESTRE])
                    pais_nac = int(fila[CH15])
                    nivel = int(fila[CH12])
                    pondera = int(fila[PONDERA_INDIVIDUO])

                    if año == año_ingresado and trim == trim_ingresado:
                        if pais_nac == 4 or pais_nac == 5:
                            total += pondera
                            if nivel == 3 or nivel == 7 or nivel == 8:
                                superior += pondera

                if total > 0:
                    porcentaje = (superior / total) * 100
                    print(f"\nEn {año_ingresado} trimestre {trim_ingresado}:")
                    print(f" Porcentaje de extranjeros con nivel universitario o superior: {porcentaje:.2f}%")
                
            except StopIteration:
                print("El archivo está vacío.")
    except PermissionError:
        print("No tienes permisos para leer este archivo. Verifica los permisos y volvé a intentar.")
    except FileNotFoundError:
        print("No se encontró el archivo. Verifica la ruta.")

def procesar3():
    """Procesa dataset de individuos y determina el período con menor desocupación de personas.

    Identifica las personas desocupadas, y construye un diccionario donde la clave es una tupla
    (año, trimestre) y el valor es la cantidad de personas desocupadas en ese período.
    """
    desocupados_por_periodo = {}
    try:
        with open(INDIVIDUAL_FILE, 'r', newline='', encoding='utf-8') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            try:
                next(reader)
                for fila in reader:
                    año = int(fila[NUM_AÑO])
                    trim = int(fila[TRIMESTRE])
                    est = int(fila[ESTADO])

                    if est == 2:
                        # Tupla para acceder a cada año y trimestre
                        clave = (año, trim)
                        if clave not in desocupados_por_periodo:
                            desocupados_por_periodo[clave] = int(fila[PONDERA_INDIVIDUO])
                        else:
                            desocupados_por_periodo[clave]+= int(fila[PONDERA_INDIVIDUO])

                if desocupados_por_periodo:
                    # Devuelve un iterable donde cada elemento es una tupla de tipo ((año, trimestre), cant_desocupados)
                    menor_desoc = min(desocupados_por_periodo.items(), key=lambda x: x[1])
                    print(f"La menor desocupación fue en el año: {menor_desoc[0][0]}, trimestre: {menor_desoc[0][1]} con {menor_desoc[1]} personas desocupadas")

            except StopIteration:
                print("El archivo está vacío.")
    except PermissionError:
        print("No tienes permisos para leer este archivo. Verifica los permisos y volvé a intentar.")
    except FileNotFoundError: 
        print("No se encontró el archivo. Verifica la ruta.")

def obtener_periodo_reciente(path):
    """
    Recorre el archivo y calcula el año y trimestre más reciente.

    Args:
        path: ruta al archivo csv que voy a procesar, puede tomar dos valores: INDIVIDUAL_FILE y HOGAR_FILE.
    
    Returns:
        Una tupla (año, trimestre) que referencia al período más reciente encontrado.
    """
    max_año = -1
    max_trim = -1
    try:
        with open(path, 'r', newline='', encoding='utf-8') as archivo:
            try:
                encabezado = archivo.readline().strip().split(';')
                idx_año = encabezado.index('ANO4')
                idx_trim = encabezado.index('TRIMESTRE')
                
                for linea in archivo:
                    columnas = linea.strip().split(';')
                    año = int(columnas[idx_año])
                    trim = int(columnas[idx_trim])

                    if (año > max_año) or (año == max_año and trim > max_trim):
                        max_año = año
                        max_trim = trim      
            except StopIteration:
                print("El archivo está vacío.")  
    except PermissionError:
        print("No se pudo acceder al archivo.")
    except FileNotFoundError:
        print("No se encontró el archivo. Verifica la ruta.")

    return (max_año, max_trim)

def contar_personas_nivel6(path, periodo_indiv):
    """
    Recorre el archivo de individuos y devuelve los hogares que tienen al menos 2 personas con nivel educativo 6 (superior universitario completo).

    Args:
        path: ruta al archivo de individuos.
        periodo_indiv: tupla (año, trimestre) con el período más reciente.

    Returns:
        Un diccionario con clave (CODUSU, NRO_HOGAR) y valor num de aglomerado, que solo incluye hogares con 2 o más personas con nivel educativo 6.
    """
    hogares_nivel6 = {}
    hogares_validos = {}
    with open(path, 'r', newline='', encoding='utf-8') as archivo:
        reader = csv.reader(archivo, delimiter=';')
        next(reader) 

        for fila in reader:
            año = int(fila[NUM_AÑO])
            trim = int(fila[TRIMESTRE])

            # Filtro, solo me interesan los datos del período más reciente
            if (año, trim) != periodo_indiv:
                continue

            if (int(fila[NIVEL_ED]) == 6):
                codusu = fila[CODUSU]
                num_hogar = int(fila[NRO_HOGAR])
                aglomerado = int(fila[AGLOMERADO_INDIVIDUO])
            
            clave = (codusu, num_hogar)
            hogares_nivel6[clave] = hogares_nivel6.get(clave, 0) + 1

            # Si tiene 2 o más, guardo datos del hogar en otra estructura
            if (hogares_nivel6[clave] == 2):
                hogares_validos[clave] = aglomerado
    return hogares_validos

def contar_hogares_por_aglomerado(path, periodo_hogar, hogares_validos):
    """
    Recorre el archivo de hogares y contabiliza los hogares que tienen al menos 2 personas con nivel educativo 6 (superior universitario completo) y
    la cantidad total de hogares por aglomerado.

    Args:
        path: Ruta al archivo de hogares.
        periodo_hogar: Tupla (año, trimestre) con el período más reciente.
        hogares_validos: Diccionario cuyas claves son tuplas (CODUSU, NRO_HOGAR) de hogares válidos, y sus valores indican el aglomerado.

    Returns:
        total_hogares: Diccionario que contabiliza la cantidad de hogares en total de cada aglomerado.
        hogares_validos_por_aglo: Diccionario que contabiliza la cantidad de hogares válidos por aglomerado
    """
    total_hogares = {}
    hogares_validos_por_aglo = {}

    with open(path, 'r', newline='', encoding='utf-8') as archivo:
        reader = csv.reader(archivo, delimiter=';')
        next(reader)
       
        for fila in reader:
            año = int(fila[NUM_AÑO])
            trim = int(fila[TRIMESTRE])
            if (año, trim) != periodo_hogar:
                continue

            codusu = fila[CODUSU]
            nro_hogar = int(fila[NRO_HOGAR])
            aglomerado = int(fila[AGLOMERADO_HOGAR])
            pondera = int(fila[PONDERA_HOGAR])
            clave = (codusu, nro_hogar)
            
            # Sumo al total general de hogares el valor de pondera
            total_hogares[aglomerado] = total_hogares.get(aglomerado, 0) + pondera

            # Si ese (codusu, nro_hogar) está en hogares_validos, lo agrego al nuevo diccionario y le sumo pondera
            if clave in hogares_validos:
                hogares_validos_por_aglo[aglomerado] = hogares_validos_por_aglo.get(aglomerado, 0) + pondera
    
    return total_hogares, hogares_validos_por_aglo

def calcular_ranking(hogares_validos_por_aglo, total_hogares):
    """
    Calcula el porcentaje de hogares válidos sobre el total de hogares por aglomerado y muestra un ranking con los primeros 5 aglomerados con mayor porcentaje.

    Args:
        hogares_validos_por_aglo: Diccionario que almacena la cantidad de hogares válidos por aglomerado.
        total_hogares: Diccionario que almacena la cantidad de hogares en total de cada aglomerado.
    """
    porcentajes = {}

    for aglo in hogares_validos_por_aglo:
        total = total_hogares.get(aglo, 0)
        if total > 0:
            porcentaje = (hogares_validos_por_aglo[aglo] / total) * 100
            porcentajes[aglo] = porcentaje

    # Tomo el diccionario de porcentajes como una lista de tuplas, y lo ordeno de mayor a menor. Me quedo con los primeros 5
    ranking = sorted(porcentajes.items(), key=lambda x: x[1], reverse=True)[:5]

    print("\nRanking 5 aglomerados con mayor porcentaje de hogares con al menos dos ocupantes con estudios superiores completos:")
    for pos, elem in enumerate(ranking, start=1):
        aglomerado = elem[0]
        porcentaje = elem[1]
        print(f"{pos}. Aglomerado {aglomerado}: {porcentaje:.2f}%")

def procesar4():
    """
    Procesa los archivos de hogares e individuos para generar un ranking de los 5 aglomerados
    con mayor porcentaje de hogares con dos o más personas con estudios universitarios completos.
    """
    periodo_indiv = obtener_periodo_reciente(INDIVIDUAL_FILE)
    periodo_hogar = obtener_periodo_reciente(HOGAR_FILE)
    
    if periodo_indiv and periodo_hogar:
        print(f"Último período individuales: Año {periodo_indiv[0]}, trimestre {periodo_indiv[1]}")
        print(f"Último período hogares: Año {periodo_hogar[0]}, trimestre {periodo_hogar[1]}")    
        hogares_validos = contar_personas_nivel6(INDIVIDUAL_FILE, periodo_indiv)

        total_hogares, hogares_validos_por_aglo = contar_hogares_por_aglomerado(HOGAR_FILE, periodo_hogar, hogares_validos)
        calcular_ranking(hogares_validos_por_aglo, total_hogares)     
    else:
        print("No se pudo obtener el período más reciente de alguno de los dos archivos.")

def procesar5(diccionario, fila):
    """Actualiza la informacion de un diccionario de aglomerados que guarda la cantidad de vivientas y tambien aquellas cuales solo sean ocupadas por sus propietarios
    (pos 0 y 1).

    Args:
        diccionario (dic): Informacion de los aglomerados.
        fila (list): Linea en mi archivo sobre la cual voy a actualizar mi diccionario.
    """
    # II7 -> 1 o 2 = propietario
    # regimen de tenencia
    valor = int(fila[PONDERA_HOGAR])
    # pos 0 = total pondera
    # pos 1 = total de propietarios por region
    diccionario[fila[AGLOMERADO_HOGAR]][TOTALVIVIENDAS] += valor
    if fila[II7] in ["1", "2"]:
        diccionario[fila[AGLOMERADO_HOGAR]][VIVIENDASPROPIAS] += valor


def procesar6(diccionario, fila):
    """Actualiza la informacion de un diccionario de aglomerados que guarda datos de la cantidad de viviendas por aglomerado que tenganmás de dos ocupantes
    y sin baño. Informar también la cantidad de ellas.

    Args:
        diccionario (dic): Informacion de los aglomerados.
        fila (list): Linea en mi archivo sobre la cual voy a actualizar mi diccionario.
    """
    valor = int(fila[PONDERA_HOGAR])
    # II7 -> 4, 5, 6 o 7 = ocupante
    if (
        (fila[II7] in ["4", "5", "6", "7"])
        and (fila[BAÑO] == "4")
        and (int(fila[HABITANTES]) >= 2)
    ):
        diccionario[fila[AGLOMERADO_HOGAR]][OCUPSINBAÑO] += valor


def armardic5y6():
    """Crea un diccionario separado por aglomerados y en base a este calcula:
    -De cada aglomerado el porcentaje de viviendas ocupadas por sus propietarios.
    -el aglomerado con mayor cantidad de viviendas con más de dos ocupantes y sin baño.
    """
    dic_aglomerados = {}
    try:
        with open(HOGAR_FILE, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.reader(archivo, delimiter=";")
            try:
                next(reader)  # Saltar la primera fila (encabezados)
                for fila in reader:
                    agl = fila[AGLOMERADO_HOGAR]
                    if agl not in dic_aglomerados:
                        dic_aglomerados[agl] = [0, 0, 0]
                    procesar5(dic_aglomerados, fila)
                    procesar6(dic_aglomerados, fila)
                print("/" * 10, "Viviendas ocupadas por los propietarios", "/" * 10)
                for aglomerado, valores in dic_aglomerados.items():
                    print(
                        f"-Aglomerado {aglomerado}: {((valores[VIVIENDASPROPIAS] / valores[TOTALVIVIENDAS])* 100):.2f}%"
                    )
                maximo = max(dic_aglomerados.items(), key=lambda x: x[1][2])
                print(
                    f"El aglomerado con mayor cantidad de viviendas con más de dos ocupantes y sin baño es {maximo[0]} con un total de {maximo[1][OCUPSINBAÑO]} viviendas."
                )
            except StopIteration:
                print("El archivo está vacío.")
    except FileNotFoundError:
        print(
            "No se encontró el archivo. Verifica la ruta."
        )
    except PermissionError:
        print(
            "No tienes permisos para escribir este archivo, por favor inténtalo de nuevo y asegúrate de tener dichos permisos."
        )


def procesar7():
    """Crea un diccionario separado por aglomerados y en base a este calcula el porcentaje de personas que hayan cursado al
    menos en nivel universitario o superior.
    """
    dic_aglomerados = {}
    try:
        with open(INDIVIDUAL_FILE, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.reader(archivo, delimiter=";")
            try:
                next(reader)
                for fila in reader:
                    agl = fila[AGLOMERADO_INDIVIDUO]
                    if agl not in dic_aglomerados:
                        dic_aglomerados[agl] = [0, 0]
                    dic_aglomerados[agl][0] += int(fila[PONDERA_INDIVIDUO])
                    if fila[CH12] in ["7", "8"]:
                        dic_aglomerados[agl][1] += int(fila[PONDERA_INDIVIDUO])
                for agl in dic_aglomerados:
                    terciario = dic_aglomerados[agl][1] / dic_aglomerados[agl][0] * 100
                    if terciario > 0:
                        print(
                            f"aglomerado: {agl} tiene {terciario:.2f}% que  hayan cursado al menos en nivel universitario o superior."
                        )
            except StopIteration:
                print("El archivo está vacío.")
    except FileNotFoundError:
        print(
            "No se encontró el archivo. Verifica la ruta."
        )
    except PermissionError:
        print(
            "No tienes permisos para escribir este archivo, por favor inténtalo de nuevo y asegúrate de tener dichos permisos."
        )

def procesar8():
    """Calcula el porcentaje de inquilinos por región y las ordena de forma descendente.

        Returns: Lista de tuplas: (region, porcentaje)
    """
    personas_totales = {}
    personas_inquilinos = {}

    try:
        with open(HOGAR_FILE, encoding="utf-8") as f:
            reader = csv.reader(f, delimiter=";")
            next(reader)

            for fila in reader:
                region = fila[REGION]
                tenencia = fila[II7]
                ix_tot = int(fila[HABITANTES])
                pondera = int(fila[PONDERA_HOGAR])

                personas = ix_tot * pondera

                #   Se acumula totales por región
                if region not in personas_totales:
                    personas_totales[region] = 0
                    personas_inquilinos[region] = 0

                personas_totales[region] += personas

                if tenencia == "3":
                    personas_inquilinos[region] += personas
    except FileNotFoundError:
        print(
            "El archivo no existe."
        )
    except PermissionError:
        print(
            "No tienes permisos para leer este archivo."
        )

    # Se calcula y se ordena por porcentaje descendente
    regiones_ordenadas = []

    for region, total in personas_totales.items():
        inquilinos = personas_inquilinos[region]
        porcentaje = (inquilinos / total) * 100 if total > 0 else 0
        regiones_ordenadas.append((region, porcentaje))

    return regiones_ordenadas.sort(key=lambda x: x[1], reverse=True)

def procesar10():
    """
    Lee un archivo CSV con datos individuales y calcula el porcentaje de personas
    mayores de 18 años con nivel educativo superior (nivel 3) para dos aglomerados
    seleccionados por el usuario, agrupado por año y trimestre.

    Muestra los resultados en una tabla por consola.

    Maneja errores si el archivo no existe, está vacío o no se puede leer.
    """
    try:
        with open(INDIVIDUAL_FILE, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.reader(archivo, delimiter=";")
            try:
                next(reader)
                a = int(input("ingrese un aglomerado a:"))
                b = int(input("ingrese un aglomerado b:"))
                aglomerados_deseados = [a, b]
                diccionario = {}
                solo_aglomerados = list(filter(lambda fila: int(fila[AGLOMERADO_INDIVIDUO]) in aglomerados_deseados, reader))
                total = 0
                cumple = 1
                for fila in solo_aglomerados:
                    año = int(fila[NUM_AÑO])
                    trim = int(fila[TRIMESTRE])
                    aglo = int(fila[AGLOMERADO_INDIVIDUO])
                    if año not in diccionario:
                        diccionario[año] = {}
                    if trim not in diccionario[año]:
                        diccionario[año][trim] = {}
                    if aglo not in diccionario[año][trim]:
                        diccionario[año][trim][aglo] = [0, 0]
                    diccionario[año][trim][aglo][total] += int(fila[PONDERA_INDIVIDUO])
                    if int(fila[CH06]) >= 18 and int(fila[NIVEL_ED]) == 3:
                        diccionario[año][trim][aglo][cumple] += int(fila[PONDERA_INDIVIDUO])
                print(f"{'Año':^10}{'Trimestre':^15}{'Aglomerado A':>23}{'Aglomerado B':>20}")
                print("-" * 71)
                for año, trimestres in diccionario.items():
                    for trimestre, aglomerados in trimestres.items():
                        porcentaje_a = diccionario[año][trimestre][a][cumple] / diccionario[año][trimestre][a][total]  * 100
                        porcentaje_b = diccionario[año][trimestre][b][cumple] / diccionario[año][trimestre][b][total]  * 100
                        print(f"{año:^10}{trimestre:^15}{porcentaje_a:>19.2f}%{porcentaje_b:>19.2f}%")
            except StopIteration:
                print("El archivo está vacío.")
    except FileNotFoundError:
        print("No se encontró el archivo. Verifica la ruta.")
    except PermissionError:
        print("No tienes permisos para leer este archivo. Verifica los permisos y volvé a intentar.")

def obtener_jubilados(ult_trimestre):
    """
    Recorre el archivo individuos y crea un diccionario de jubilados para un trimestre específico.

    Un jubilado se identifica por tener CAT_INAC == 1.  
    La clave del diccionario es (codusu, nro_hogar) y el valor es su ponderador.

    Args:
        ult_trimestre: Tupla (año, trimestre) que indica el período a filtrar.

    Returns:
        jubilados: Diccionario que almacena los jubilados del período indicado.
    """
    jubilados = {}
    try:
        with open(INDIVIDUAL_FILE, 'r', newline='', encoding='utf-8') as archivo:
            try:
                reader = csv.reader(archivo, delimiter=';')
                next(reader) 

                for fila in reader:
                        año = int(fila[NUM_AÑO])
                        trim = int(fila[TRIMESTRE])
                        
                        if (año, trim) != ult_trimestre:
                            continue
                        if int(fila[CAT_INAC]) == 1:  # jubilado
                            codusu = fila[CODUSU]
                            num_hogar = int(fila[NRO_HOGAR])
                            pondera = int(fila[PONDERA_INDIVIDUO])
                            # Si es jubilado, agrego el hogar y su pondera al diccionario
                            clave = (codusu, num_hogar)
                            jubilados[clave] = pondera
            except StopIteration:
                print("El archivo está vacío.")
    except FileNotFoundError:
        print("No se encontró el archivo. Verifica la ruta.")
    except PermissionError:
        print("No tienes permisos para leer este archivo. Verifica los permisos y volvé a intentar.")
    return jubilados

def cant_jubilados_aglomerado(ult_trimestre, jubilados):
    """
    Calcula la cantidad de jubilados por aglomerado, tanto el total de jubilados
    como los que viven en vivienda insuficiente.

    Args:
        ult_trimestre: Tupla (año, trimestre) que indica el período a filtrar.
        jubilados: Diccionario que almacena datos de hogar y cantidades ponderadas de jubilados.

    Returns:
        estadisticas_aglomerado: Diccionario con cantidades ponderadas de jubilados (el total y las
	    que cumplen con condición de habitabilidad = 'Insuficiente')
    """
    estadisticas_aglomerado = {}
    try:
        with open(HOGAR_FILE, 'r', newline='', encoding='utf-8') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            next(reader)  

            for fila in reader:
                    año = int(fila[NUM_AÑO])
                    trim = int(fila[TRIMESTRE])
                    if (año, trim) != ult_trimestre:
                        continue

                    codusu = fila[CODUSU]
                    num_hogar = int(fila[NRO_HOGAR])
                    aglomerado = int(fila[AGLOMERADO_HOGAR])
                    cond_habitabilidad = fila[COND_HABITABILIDAD]

                    clave = (codusu, num_hogar)
                    if clave in jubilados:
                        pondera_indiv = jubilados[clave]

                        if aglomerado not in estadisticas_aglomerado:
                            estadisticas_aglomerado[aglomerado] = {'total_pondera': 0, 'insuf_pondera': 0}

                        estadisticas_aglomerado[aglomerado]['total_pondera'] += pondera_indiv

                        if cond_habitabilidad == 'Insuficiente':
                            estadisticas_aglomerado[aglomerado]['insuf_pondera'] += pondera_indiv
    except FileNotFoundError:
        print("No se encontró el archivo de hogares.")
    except PermissionError:
        print("No tienes permisos para leer este archivo.")
    return estadisticas_aglomerado

def mostrar_porcentajes(jubilados_por_aglomerado):
    """
    Calcula e imprime por aglomerado el porcentaje de jubilados que viven en vivienda insuficiente.

    Args:
        jubilados_por_aglomerado: Diccionario con cantidades ponderadas de jubilados.
    """
    for aglomerado, datos in jubilados_por_aglomerado.items():
        total = datos['total_pondera']
        insuf = datos['insuf_pondera']
        porcentaje = ((insuf / total) * 100) if total > 0 else 0
        print(f"Aglomerado {aglomerado}: {porcentaje:.2f}% de jubilados con vivienda insuficiente")

def procesar12():
    """
    Procesa ambos archivos y calcula e imprime el porcentaje de jubilados
    que viven en vivienda insuficiente por aglomerado en el último trimestre.
    """
    periodo_indiv = obtener_periodo_reciente(INDIVIDUAL_FILE)
    periodo_hogar = obtener_periodo_reciente(HOGAR_FILE)
    cant_jubilados = obtener_jubilados(periodo_indiv)
    jubilados_por_aglomerado = cant_jubilados_aglomerado(periodo_hogar, cant_jubilados)
    mostrar_porcentajes(jubilados_por_aglomerado)

if __name__ == "__main__":
    procesar12()
