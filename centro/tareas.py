"""Smart Task Manager · Unidad 01. Conserva la terminal y trabaja aquí."""


def crear_tarea(identificador, titulo, prioridad, taller_id=None):
    """Devuelve un diccionario nuevo por llamada."""
    # >>> TODO 1.1 · Crea los cinco campos. La tarea empieza pendiente.
    raise NotImplementedError("Completa 1.1")
    # <<< TODO 1.1


def ficha(tarea):
    """Devuelve una línea legible sin modificar la tarea."""
    # >>> TODO 1.2 · Usa las claves, nunca el orden de los campos.
    raise NotImplementedError("Completa 1.2")
    # <<< TODO 1.2


def completar(tarea):
    """Devuelve una copia completada y conserva el registro original."""
    # >>> TODO 1.3 · Copia, actualiza y devuelve.
    raise NotImplementedError("Completa 1.3")
    # <<< TODO 1.3


def demostracion():
    """Dos tareas con igual título cambian de posición."""
    # >>> TODO 1.4 · Devuelve dos fichas en el orden pedido en la misión.
    raise NotImplementedError("Completa la misión")
    # <<< TODO 1.4


if __name__ == "__main__":
    for linea in demostracion():
        print(linea)
