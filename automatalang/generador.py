PENDIENTE = "la generacion de codigo en {} esta pendiente: ver docs/TAREAS.md, tarea 3"


def generar_python(afd):
    raise NotImplementedError(PENDIENTE.format("python"))


def generar_javascript(afd):
    raise NotImplementedError(PENDIENTE.format("javascript"))


GENERADORES = {
    "python": generar_python,
    "javascript": generar_javascript,
}
