from .automatas import AFD, AFND, formatear_conjunto

SUMIDERO = "∅"
LONGITUD_MAXIMA_DE_NOMBRE = 15


def alcanzables(automata):
    sucesores = {}
    for origen, _, destino in automata.transiciones():
        if origen not in sucesores:
            sucesores[origen] = set()
        sucesores[origen].add(destino)
    visitados = {automata.inicial}
    pendientes = [automata.inicial]
    while pendientes:
        actual = pendientes.pop()
        for destino in sucesores.get(actual, set()):
            if destino not in visitados:
                visitados.add(destino)
                pendientes.append(destino)
    return visitados


def productivos(automata):
    predecesores = {}
    for origen, _, destino in automata.transiciones():
        if destino not in predecesores:
            predecesores[destino] = set()
        predecesores[destino].add(origen)
    visitados = set(automata.finales)
    pendientes = list(automata.finales)
    while pendientes:
        actual = pendientes.pop()
        for origen in predecesores.get(actual, set()):
            if origen not in visitados:
                visitados.add(origen)
                pendientes.append(origen)
    return visitados


def como_afnd(automata):
    if isinstance(automata, AFND):
        return automata
    delta = {}
    for clave, destino in automata.delta.items():
        delta[clave] = {destino}
    return AFND(automata.nombre, list(automata.alfabeto), list(automata.estados), automata.inicial, set(automata.finales), delta)


def determinizar(automata, nombre):
    afnd = como_afnd(automata)
    inicial = frozenset(afnd.clausura({afnd.inicial}))
    descubiertos = [inicial]
    pendientes = [inicial]
    transiciones = {}
    while pendientes:
        conjunto = pendientes.pop(0)
        for simbolo in afnd.alfabeto:
            destino = frozenset(afnd.clausura(afnd.mover(conjunto, simbolo)))
            if destino not in descubiertos:
                descubiertos.append(destino)
                pendientes.append(destino)
            transiciones[(conjunto, simbolo)] = destino
    etiquetas = []
    for conjunto in descubiertos:
        etiquetas.append(formatear_conjunto(conjunto, afnd.estados))
    usar_etiquetas = True
    for etiqueta in etiquetas:
        if len(etiqueta) > LONGITUD_MAXIMA_DE_NOMBRE:
            usar_etiquetas = False
    nombres = {}
    equivalencias = {}
    for indice, conjunto in enumerate(descubiertos):
        if usar_etiquetas:
            nombres[conjunto] = etiquetas[indice]
        else:
            nombres[conjunto] = f"D{indice}"
        equivalencias[nombres[conjunto]] = etiquetas[indice]
    delta = {}
    for (origen, simbolo), destino in transiciones.items():
        delta[(nombres[origen], simbolo)] = nombres[destino]
    estados = []
    finales = set()
    for conjunto in descubiertos:
        estados.append(nombres[conjunto])
        if len(conjunto & afnd.finales) > 0:
            finales.add(nombres[conjunto])
    afd = AFD(nombre, list(afnd.alfabeto), estados, nombres[inicial], finales, delta)
    return afd, equivalencias


def completar(afd, alfabeto=None):
    if alfabeto is None:
        alfabeto = afd.alfabeto
    alfabeto = list(alfabeto)
    delta = dict(afd.delta)
    estados = list(afd.estados)
    faltantes = []
    for estado in estados:
        for simbolo in alfabeto:
            if (estado, simbolo) not in delta:
                faltantes.append((estado, simbolo))
    if len(faltantes) > 0:
        sumidero = SUMIDERO
        if sumidero in estados:
            sumidero = SUMIDERO + "'"
        estados.append(sumidero)
        for clave in faltantes:
            delta[clave] = sumidero
        for simbolo in alfabeto:
            delta[(sumidero, simbolo)] = sumidero
    return AFD(afd.nombre, alfabeto, estados, afd.inicial, set(afd.finales), delta)


def quitar_inalcanzables(afd):
    utiles = alcanzables(afd)
    estados = []
    for estado in afd.estados:
        if estado in utiles:
            estados.append(estado)
    delta = {}
    for (origen, simbolo), destino in afd.delta.items():
        if origen in utiles:
            delta[(origen, simbolo)] = destino
    return AFD(afd.nombre, list(afd.alfabeto), estados, afd.inicial, afd.finales & utiles, delta)


def refinar_particion(afd):
    clase = {}
    for estado in afd.estados:
        if estado in afd.finales:
            clase[estado] = 1
        else:
            clase[estado] = 0
    while True:
        numero_por_firma = {}
        nueva_clase = {}
        for estado in afd.estados:
            firma = [clase[estado]]
            for simbolo in afd.alfabeto:
                firma.append(clase[afd.delta[(estado, simbolo)]])
            firma = tuple(firma)
            if firma not in numero_por_firma:
                numero_por_firma[firma] = len(numero_por_firma)
            nueva_clase[estado] = numero_por_firma[firma]
        if len(set(nueva_clase.values())) == len(set(clase.values())):
            return clase
        clase = nueva_clase


def minimizar(afd, nombre):
    completo = completar(quitar_inalcanzables(afd))
    clase = refinar_particion(completo)
    grupos = {}
    for estado in completo.estados:
        numero = clase[estado]
        if numero not in grupos:
            grupos[numero] = []
        grupos[numero].append(estado)
    etiquetas = {}
    for numero, miembros in grupos.items():
        if len(miembros) == 1:
            etiquetas[numero] = miembros[0]
        else:
            etiquetas[numero] = "[" + ",".join(miembros) + "]"
    usar_etiquetas = True
    for etiqueta in etiquetas.values():
        if len(etiqueta) > LONGITUD_MAXIMA_DE_NOMBRE:
            usar_etiquetas = False
    nombres = {}
    for numero in grupos:
        if usar_etiquetas:
            nombres[numero] = etiquetas[numero]
        else:
            nombres[numero] = f"C{numero}"
    delta = {}
    for numero, miembros in grupos.items():
        representante = miembros[0]
        for simbolo in completo.alfabeto:
            destino = completo.delta[(representante, simbolo)]
            delta[(nombres[numero], simbolo)] = nombres[clase[destino]]
    finales = set()
    for estado in completo.finales:
        finales.add(nombres[clase[estado]])
    minimo = AFD(nombre, list(completo.alfabeto), list(nombres.values()), nombres[clase[completo.inicial]], finales, delta)
    clases_por_nombre = {}
    for numero, miembros in grupos.items():
        clases_por_nombre[nombres[numero]] = miembros
    return minimo, clases_por_nombre


def a_afd_completo(automata, alfabeto):
    if isinstance(automata, AFD):
        afd = automata
    else:
        afd, _ = determinizar(automata, automata.nombre)
    return completar(afd, alfabeto)


def diferencia_minima(primero, segundo):
    alfabeto = sorted(set(primero.alfabeto) | set(segundo.alfabeto))
    afd_a = a_afd_completo(primero, alfabeto)
    afd_b = a_afd_completo(segundo, alfabeto)
    inicio = (afd_a.inicial, afd_b.inicial)
    cadena_para_llegar = {inicio: ""}
    pendientes = [inicio]
    while pendientes:
        estado_a, estado_b = pendientes.pop(0)
        a_acepta = estado_a in afd_a.finales
        b_acepta = estado_b in afd_b.finales
        if a_acepta != b_acepta:
            return cadena_para_llegar[(estado_a, estado_b)]
        for simbolo in alfabeto:
            siguiente = (afd_a.delta[(estado_a, simbolo)], afd_b.delta[(estado_b, simbolo)])
            if siguiente not in cadena_para_llegar:
                cadena_para_llegar[siguiente] = cadena_para_llegar[(estado_a, estado_b)] + simbolo
                pendientes.append(siguiente)
    return None
