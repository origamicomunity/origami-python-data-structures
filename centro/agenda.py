"""Unidad 03 · Ejecuta python3 -m centro.agenda desde la raíz del proyecto."""
from .tareas import crear_tarea, completar, ficha
from .colecciones import auditar, lote_de_prueba, ids_en_orden


def consultar(tareas, identificador):
    """Devuelve una copia de la tarea o None si el ID no existe."""
    # >>> TODO 3.1 · Recorre hasta encontrar el ID o agotar la lista.
    raise NotImplementedError("Completa 3.1")
    # <<< TODO 3.1


def agregar(tareas, nueva):
    """Devuelve (lista nueva, 'creada' o 'duplicada')."""
    # >>> TODO 3.2 · Consulta el ID antes de agregar una copia del registro.
    raise NotImplementedError("Completa 3.2")
    # <<< TODO 3.2


def completar_por_id(tareas, identificador):
    """Devuelve (lista nueva, 'completada', 'ya hecha' o 'ausente')."""
    # >>> TODO 3.3 · Reutiliza completar sin alterar la entrada.
    raise NotImplementedError("Completa 3.3")
    # <<< TODO 3.3


def eliminar_por_id(tareas, identificador):
    """Devuelve (lista nueva, 'eliminada' o 'ausente')."""
    # >>> TODO 3.4 · Conserva las demás tareas en el orden recibido.
    raise NotImplementedError("Completa la eliminación")
    # <<< TODO 3.4


def sesion(tareas):
    """Devuelve el informe de la misión como una lista de seis cadenas."""
    # >>> TODO 3.5 · Crea la 42, completa la 31, elimina la 27 y consulta el resultado.
    raise NotImplementedError("Completa el informe")
    # <<< TODO 3.5


if __name__ == "__main__":
    aceptadas, descartes, revisar = auditar(lote_de_prueba())
    for linea in sesion(aceptadas):
        print(linea)
