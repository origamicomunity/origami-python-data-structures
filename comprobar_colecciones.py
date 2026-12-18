"""Pruebas de la unidad 02. Cada ejecución usa datos nuevos, en memoria."""
import ast
from copy import deepcopy
import inspect
from unittest.mock import patch

from centro import colecciones as c
from centro.tareas import crear_tarea, ficha

def pedir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def comparar(valor, esperado, nombre):
    pedir(type(valor) is type(esperado) and valor == esperado,
          f"{nombre} esperaba {esperado!r} y recibió {valor!r}.")


def comprobar(nivel):
    if nivel == 1:
        for tarea in [crear_tarea(45, "Diseñar", "alta"), crear_tarea(8, "Estudiar", "media", "T03")]:
            otra = crear_tarea(90, "Revisar", "baja")
            for lote in [[], [tarea], [otra, tarea, otra], [tarea, otra, tarea]]:
                antes = deepcopy(lote)
                ids = c.ids_en_orden(lote)
                comparar(ids, [t["id"] for t in antes], "La lista de ID")
                pedir(lote == antes and ids is not lote, "Devuelve una lista nueva sin editar la entrada.")
        return
    if nivel == 2:
        for t in [crear_tarea(95, "Leer", "media"), crear_tarea(45, "Ensayo | A", "alta", "T02"),
                  crear_tarea(8, "leer", "baja", "T02")]:
            antes = t.copy()
            comparar(c.clave_revision(t), (antes["taller_id"], antes["title"]), "La tupla de revisión")
            pedir(t == antes, "No cambies el registro al obtener su clave.")
        return
    if nivel == 3:
        arbol = ast.parse(inspect.getsource(c.auditar))
        pedir(any(isinstance(n, (ast.Set, ast.SetComp)) or
                  (isinstance(n, ast.Call) and getattr(n.func, "id", "") == "set")
                  for n in ast.walk(arbol)), "Usa conjuntos dentro de auditar para recordar los ID y las claves.")
    a = crear_tarea(81, "Leer", "alta", "T02")
    b = crear_tarea(4, "Leer", "baja")
    eco = crear_tarea(81, "Viajar", "baja")
    nueva = crear_tarea(30, "Viajar", "media")
    otra = crear_tarea(62, "Leer", "media", "T02")
    sin = crear_tarea(7, "Leer", "media")
    for lote, indices, descartes, avisos in [
        ([], [], [], []), ([a], [0], [], []),
        ([a, b, a.copy(), otra], [0, 1, 3], [2], [62]),
        ([b, b, sin, b, sin], [0, 2], [1, 3, 4], [7]),
        ([a, eco, nueva, b, sin, otra], [0, 2, 3, 4, 5], [1], [7, 62]),
        ([eco, a, otra, nueva], [0, 2, 3], [1], [30]),
        ([otra, a, dict(a, id=12)], [0, 1, 2], [], [81, 12]),
    ]:
        antes = deepcopy(lote)
        aceptadas = [antes[i] for i in indices]
        if nivel == 3:
            with patch.object(c, "clave_revision", wraps=c.clave_revision) as clave:
                resultado = c.auditar(lote)
                pedir(not lote or clave.called, "Reutiliza clave_revision para comparar las tareas aceptadas.")
            pedir(type(resultado) is tuple and len(resultado) == 3, "Devuelve tres listas dentro de una tupla.")
            pedir(resultado[0] is not lote, "Construye una lista de aceptadas independiente.")
            comparar(resultado[0], aceptadas, "La primera aparición de cada ID")
            comparar(resultado[1], descartes, "La lista de índices originales descartados")
            comparar(resultado[2], avisos, "Los ID para revisar. Usa solo claves de tareas aceptadas. Se")
        else:
            with patch.object(c, "auditar", wraps=c.auditar) as aud, \
                 patch.object(c, "ids_en_orden", wraps=c.ids_en_orden) as ids, \
                 patch.object(c, "ficha", wraps=c.ficha) as presentar:
                lineas = c.informe(lote)
                pedir(not lote or (aud.called and ids.called and presentar.called),
                      "Reutiliza auditar, ids_en_orden y ficha al preparar el informe.")
            resumen = [f"Entrada: {[t['id'] for t in antes]}", f"Aceptadas: {[t['id'] for t in aceptadas]}",
                       f"Índices descartados: {descartes}", f"Revisar: {avisos}"]
            comparar(lineas, resumen + [ficha(t) for t in aceptadas], "El informe")
        pedir(antes == lote, "Conserva el orden y todos los campos del lote original.")
