"""Unidad 05 · Ejecuta python3 -m centro.relaciones desde la raíz del proyecto."""
from .tareas import crear_tarea
from .agenda import agregar
from .busqueda import agenda_de_prueba, indexar, pendientes, ordenar


def talleres_de_prueba():
    """Catálogo ficticio compartido con las próximas entregas del proyecto."""
    return [
        {"id": "T01", "nombre": "Python", "modalidad": "virtual", "nivel": "inicial", "precio_mxn": 180, "cupos": 5},
        {"id": "T02", "nombre": "Agentes", "modalidad": "virtual", "nivel": "inicial", "precio_mxn": 300, "cupos": 6},
        {"id": "T03", "nombre": "Datos", "modalidad": "presencial", "nivel": "inicial", "precio_mxn": 100, "cupos": 8},
        {"id": "T04", "nombre": "Web", "modalidad": "virtual", "nivel": "inicial", "precio_mxn": 100, "cupos": 1},
    ]


def tareas_de_prueba():
    """Una lectura heredada conserva un código que no está en el catálogo."""
    recibida = crear_tarea(71, "Leer temario", "baja", "T99")
    tareas, _ = agregar(agenda_de_prueba(), recibida)
    return tareas


def resolver(tarea, catalogo):
    """Devuelve (estado, copia del taller o None). El catálogo ya está indexado."""
    # >>> TODO 5.1 · Distingue vinculada, sin taller y desconocida.
    raise NotImplementedError("Completa 5.1")
    # <<< TODO 5.1


def vincular(tarea, codigo, catalogo):
    """Devuelve (copia de la tarea, estado del pedido) sin alterar el original."""
    # >>> TODO 5.2 · Acepta un ID conocido o None. Rechaza códigos desconocidos.
    raise NotImplementedError("Completa 5.2")
    # <<< TODO 5.2


def describir(tarea, catalogo):
    """Devuelve una línea con ID, título y la referencia resuelta."""
    # >>> TODO 5.3 · Reutiliza resolver y conserva el código si falta el taller.
    raise NotImplementedError("Completa 5.3")
    # <<< TODO 5.3


def informe(tareas, talleres, identificador, codigo):
    """Recibe dos listas. Devuelve el resultado del cambio y las lecturas pendientes."""
    # >>> TODO 5.4 · Prepara el catálogo, aplica un cambio y presenta la selección.
    raise NotImplementedError("Completa la misión")
    # <<< TODO 5.4


if __name__ == "__main__":
    for linea in informe(tareas_de_prueba(), talleres_de_prueba(), 47, "T03"):
        print(linea)
