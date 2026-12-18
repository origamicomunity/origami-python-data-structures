"""Comprueba el filtrado, el orden y la consulta por ID sin alterar la agenda."""
import ast
from copy import deepcopy
from inspect import getsource
from unittest.mock import patch

from centro import busqueda as b
from centro.tareas import crear_tarea, completar, ficha


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def ids(tareas):
    return [t["id"] for t in tareas]


def orden(tarea):
    prioridad = ("alta", "media", "baja").index(tarea["priority"])
    return prioridad, tarea["title"].casefold(), tarea["id"]


def filtrar(lote, texto):
    return [t for t in lote if not t["completed"] and texto.strip().casefold() in t["title"].casefold()]


class IndiceObservado(dict):
    """Registra las claves consultadas sin cambiar los resultados del diccionario."""
    def __init__(self, datos):
        super().__init__(datos)
        self.leidas = set()

    def __getitem__(self, clave):
        self.leidas.add(clave)
        return super().__getitem__(clave)

    def get(self, clave, defecto=None):
        self.leidas.add(clave)
        return super().get(clave, defecto)

    def __contains__(self, clave):
        self.leidas.add(clave)
        return super().__contains__(clave)


def probar_informe(lote, texto, consultas):
    antes, pedidos = deepcopy(lote), consultas.copy()
    seleccion = filtrar(antes, texto)
    esperado = [f"Agenda: {ids(antes)}", f"Pendientes: {ids(seleccion)}",
                f"Por prioridad: {ids(sorted(seleccion, key=orden))}"]
    for n in pedidos:
        t = next((t for t in antes if t["id"] == n), None)
        detalle = "ausente" if t is None else ficha(t)
        esperado.append(f"ID {n}: {detalle}")
    indice = IndiceObservado(b.indexar(antes))
    with patch.object(b, "indexar", return_value=indice) as construir, \
         patch.object(b, "consultar", wraps=b.consultar) as recorrer, \
         patch.object(b, "pendientes", wraps=b.pendientes) as seleccionar, \
         patch.object(b, "ordenar", wraps=b.ordenar) as ordenar:
        resultado = b.informe(lote, texto, consultas)
    exigir(lote == antes and consultas == pedidos, "Conserva intactas la agenda y las consultas.")
    exigir(resultado == esperado, f"Para el filtro {texto!r} y las consultas {pedidos} esperaba {esperado!r}.")
    if lote and pedidos:
        exigir(seleccionar.called and ordenar.called, "Reutiliza pendientes y ordenar para preparar la vista.")
        exigir(construir.call_count == 1, "Construye el índice una sola vez antes de recorrer las consultas.")
        origen = construir.call_args.args[0] if construir.call_args.args else construir.call_args.kwargs.get("tareas")
        exigir(origen == antes, "Indexa la agenda completa, incluidas las tareas hechas.")
        exigir(set(pedidos) <= indice.leidas, "Consulta cada ID en el índice, también cuando no existe.")
        leidos = [c.args[1] if len(c.args)>1 else c.kwargs.get("identificador") for c in recorrer.call_args_list]
        exigir(leidos == pedidos, "Llama a consultar de la unidad 03 por cada ID solicitado, en orden.")


def comprobar(nivel):
    lote = [
        crear_tarea(21, "Leer notas", "baja"),
        completar(crear_tarea(0, "LEER", "alta", "T02")),
        crear_tarea(12, "Volver a LEER", "media", "T02"),
        crear_tarea(9, "Zeta", "alta"),
        crear_tarea(17, "leer NOTAS", "baja", "T01"),
        crear_tarea(33, "alfa", "alta"),
        crear_tarea(6, "Straße", "media"),
    ]
    if nivel == 1:
        arbol = ast.parse(getsource(b.pendientes))
        exigir(any(isinstance(n, ast.ListComp) for n in ast.walk(arbol)), "Practica la comprensión de lista dentro de pendientes.")
        exigir(b.pendientes(lote) == filtrar(lote, ""), "Sin texto devuelve todas las pendientes, en orden de entrada.")
    for datos in [[], lote[1:2], lote, lote[::-1], [crear_tarea(0, "Leer", "media")]]:
        antes = deepcopy(datos)
        if nivel == 1:
            for texto in ("", "   ", "  leEr ", "nota", "STRASSE", "xyz"):
                esperado = filtrar(antes, texto)
                salida = b.pendientes(datos, texto)
                exigir(salida == esperado and salida is not datos, f"Para {texto!r} esperaba una lista nueva con los ID {ids(esperado)}.")
                exigir(all(t is not original for t in salida for original in datos), "Copia cada registro seleccionado.")
        elif nivel == 2:
            esperado = sorted(antes, key=orden)
            with patch("builtins.sorted", wraps=sorted) as ordenar:
                salida = b.ordenar(datos)
            exigir(len(datos)<2 or any(c.kwargs.get("key") for c in ordenar.call_args_list), "Usa sorted con key para indicar el criterio.")
            exigir(salida == esperado and salida is not datos, f"Para {ids(antes)} esperaba una lista nueva en el orden {ids(esperado)}. Comprueba prioridad, título e ID.")
        elif nivel == 3:
            indice = b.indexar(datos)
            exigir(isinstance(indice, dict) and indice == {t["id"]: t for t in antes}, "Usa el ID entero como clave y conserva todos los registros.")
            exigir(all(indice[t["id"]] is not t for t in datos), "Guarda una copia del diccionario de cada tarea.")
            exigir(indice.get(777) is None, "Una clave ausente debe dar None con get.")
        else:
            probar_informe(datos, "  leeR ", [0, 777, 12, 12])
            probar_informe(datos, "xyz", [21, 9])
            probar_informe(datos, "", [])
        exigir(datos == antes, "La operación modificó la agenda original o uno de sus campos.")
    if nivel == 4:
        with patch.object(b, "indexar", return_value={}):
            try:
                b.informe(lote, "leer", [21])
            except ValueError:
                pass
            else:
                raise ValueError("Compara ambos resultados y lanza ValueError cuando difieran.")
