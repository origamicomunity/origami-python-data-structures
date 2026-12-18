"""Unidad 04 · Ejecuta python3 -m centro.busqueda desde la raíz del proyecto."""
from .tareas import crear_tarea, ficha
from .colecciones import auditar, lote_de_prueba, ids_en_orden
from .agenda import agregar, consultar, completar_por_id, eliminar_por_id


def agenda_de_prueba():
    """Reconstruye la sesión de la unidad 03 y agrega tareas para comparar."""
    actual, _, _ = auditar(lote_de_prueba())
    actual, _ = agregar(actual, crear_tarea(42, "Repasar", "alta", "T01"))
    actual, _ = completar_por_id(actual, 31)
    actual, _ = eliminar_por_id(actual, 27)
    for nueva in [
        crear_tarea(63, "Leer notas", "alta", "T02"),
        crear_tarea(58, "Leer", "baja"),
        crear_tarea(49, "Leer notas", "alta", "T01"),
        crear_tarea(47, "Leer guía", "media"),
        crear_tarea(52, "Repasar", "media", "T02"),
    ]:
        actual, _ = agregar(actual, nueva)
    return actual


def pendientes(tareas, texto=""):
    """Devuelve copias de las pendientes cuyo título contiene el texto."""
    # >>> TODO 4.1 · Combina las dos condiciones en una comprensión de lista.
    raise NotImplementedError("Completa 4.1")
    # <<< TODO 4.1


def ordenar(tareas):
    """Devuelve otra lista ordenada por prioridad, título e ID."""
    # >>> TODO 4.2 · Usa sorted y una clave que resuelva empates.
    raise NotImplementedError("Completa 4.2")
    # <<< TODO 4.2


def indexar(tareas):
    """Relaciona cada ID único con una copia de su registro completo."""
    # >>> TODO 4.3 · Construye un diccionario para consultar sin otro recorrido.
    raise NotImplementedError("Completa 4.3")
    # <<< TODO 4.3


def informe(tareas, texto, consultas):
    """Devuelve tres líneas de ID y una línea por consulta, en el orden pedido."""
    # >>> TODO 4.4 · Filtra, ordena y compara dos caminos de consulta.
    raise NotImplementedError("Completa la misión")
    # <<< TODO 4.4


if __name__ == "__main__":
    for linea in informe(agenda_de_prueba(), " LEER ", [31, 27, 49]):
        print(linea)
