## Criterios para la columna CONDICION_DE_HABITABILIDAD:

Para evaluar la habitabilidad de las viviendas se creó una nueva columna llamada CONDICION_DE_HABITABILIDAD, la cual clasifica las viviendas en cuatro categorías:
Insuficiente, regular, saludable y buena.
Se utilizaron cinco columnas clave, las cuales contienen valores 1, 2 y en algunos casos 3. 
    - IV6 (disponibilidad de agua),
    - IV7 (origen del agua),
    - IV8 (presencia de baño/letrina),
    - IV9 (ubicación del baño/letrina),
    - IV10 (tipo de baño).

Las reglas de clasificación que definimos son las siguientes:
1- Buena
    IV6 = 1: Agua por cañería dentro de la vivienda.
    IV7 = 1: Agua de red pública (agua corriente).
    IV8 = 1: Tiene baño o letrina.
    IV9 = 1: El baño o letrina está dentro de la vivienda.
    IV10 = 1: Inodoro con botón/mochila/cadena y arrastre de agua.

2- Saludable
    IV6 ∈ [1, 2]: Agua por cañería dentro de la vivienda o fuera de la vivienda pero dentro del terreno.
    IV7 ∈ [1, 2]: Agua de red pública o perforación con bomba a motor.
    IV8 = 1: Tiene baño o letrina.
    IV9 ∈ [1, 2]: El baño o letrina está dentro de la vivienda o del terreno.
    IV10 ∈ [1, 2]: Inodoro con o sin botón, pero con arrastre de agua.

3- Regular
    IV6 ∈ [2, 3]: Agua fuera de la vivienda o fuera del terreno.
    IV7 = 2: Perforación con bomba a motor.
    IV8 = 1: Tiene baño o letrina.
    IV9 ∈ [2, 3]: Baño o letrina fuera de la vivienda o del terreno.
    IV10 = 3: Letrina (sin arrastre de agua).

4- Insuficiente
    IV6 = 3: Agua fuera del terreno.
    IV7 = 3: Perforación con bomba manual.
    IV8 = 2: No tiene baño o letrina.