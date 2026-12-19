"""Unidad 06 · La terminal lee y muestra. Las operaciones devuelven datos."""
from .tareas import crear_tarea, ficha
from .agenda import agregar, consultar, completar_por_id, eliminar_por_id
from .busqueda import pendientes, ordenar
from .relaciones import vincular, describir


def leer_id(texto):
    """Los ID de la terminal son enteros no negativos. El cero es válido."""
    try:
        numero = int(texto)
    except ValueError:
        return None
    return numero if numero >= 0 else None


def alta(tareas, texto_id, titulo, prioridad, codigo, catalogo):
    """Devuelve (agenda, estado). Los cuatro datos de la operación son textos."""
    # >>> TODO 6.1 · Valida, crea, vincula y agrega sin pedir datos aquí.
    raise NotImplementedError("Completa 6.1")
    # <<< TODO 6.1


def listar(tareas, catalogo):
    """Devuelve las líneas ordenadas de las pendientes o una lista vacía."""
    # >>> TODO 6.2 · Compón las operaciones de la 04 y la 05.
    raise NotImplementedError("Completa 6.2")
    # <<< TODO 6.2


def por_taller(tareas, codigo, catalogo):
    """Recibe un código conocido y devuelve las líneas pendientes de ese taller."""
    # >>> TODO 6.4 · Cambio autónomo. Conserva el orden y los datos de la agenda.
    raise NotImplementedError("Completa la misión 6.4 en por_taller para usar el filtro.")
    # <<< TODO 6.4


def mostrar_lineas(lineas):
    if not lineas:
        print("Sin pendientes.")
    for linea in lineas:
        print(linea)


def abrir_agenda(tareas, catalogo):
    """Recibe la agenda de esta sesión y la devuelve al menú al elegir 0."""
    print("\nSMART TASK MANAGER")
    print("Talleres:", " · ".join(f"{k} {v['nombre']}" for k, v in catalogo.items()))
    print("Al salir del programa se borrarán las tareas de la sesión.")
    while True:
        print("\nN Nueva · P Pendientes · C Completar · V Ver · E Eliminar")
        print("T Por taller · 0 Volver al menú")
        opcion = input("Agenda: ").strip().upper()
        if opcion == "0":
            return tareas
        if opcion == "N":
            datos = (input("ID: "), input("Título: "), input("Prioridad (alta/media/baja): "),
                     input("Taller (Enter si no tiene): "))
            tareas, estado = alta(tareas, *datos, catalogo)
            print("Alta:", estado)
        elif opcion == "P":
            mostrar_lineas(listar(tareas, catalogo))
        elif opcion in ("C", "V", "E"):
            n = leer_id(input("ID: "))
            if n is None:
                print("ID inválido.")
            elif opcion == "V":
                tarea = consultar(tareas, n)
                print(ficha(tarea) if tarea is not None else "Tarea ausente.")
            elif opcion == "C":
                tareas, estado = completar_por_id(tareas, n)
                print(f"Completar #{n}: {estado}")
            else:
                tareas, estado = eliminar_por_id(tareas, n)
                print(f"Eliminar #{n}: {estado}")
        elif opcion == "T":
            codigo = input("Taller: ").strip()
            if codigo not in catalogo:
                print("Taller desconocido.")
                continue
            try:
                lineas = por_taller(tareas, codigo, catalogo)
            except NotImplementedError as aviso:
                print(aviso)
                continue
            mostrar_lineas(lineas)
        else:
            print("Opción de agenda inválida.")
