"""Comprueba las operaciones por ID y la conservación de las versiones anteriores."""
from copy import deepcopy
from unittest.mock import patch
from centro import agenda as a
from centro.tareas import crear_tarea, completar, ficha


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def verificar_cambio(funcion, entrada, argumento, esperado, estado):
    antes = deepcopy(entrada)
    dato = deepcopy(argumento)
    resultado = funcion(entrada, argumento)
    exigir(entrada == antes and argumento == dato, "La operación modificó los datos de entrada.")
    exigir(isinstance(resultado, tuple) and len(resultado) == 2, "Devuelve el par (lista nueva, estado).")
    lista, aviso = resultado
    exigir(isinstance(lista, list) and lista is not entrada, "Devuelve una lista nueva incluso si nada cambió.")
    exigir(aviso == estado, f"Con {dato!r} esperaba el estado {estado!r}, recibí {aviso!r}.")
    exigir(lista == esperado, f"Revisa los campos y el orden. Esperaba {esperado!r}, recibí {lista!r}.")
    return lista


def comprobar(nivel):
    uno = crear_tarea(0, "Leer", "media")
    dos = crear_tarea(63, "Leer", "baja", "T02")
    tres = completar(crear_tarea(7, "Leer", "alta", "T02"))
    for lote in [[], [dos], [tres, uno, dos], [dos, tres, uno]]:
        antes = deepcopy(lote)
        for n in [0, 7, 63, 98]:
            actual = next((t for t in lote if t["id"] == n), None)
            if nivel == 1:
                valor = a.consultar(lote, n)
                exigir(lote == antes, "La consulta debe conservar la agenda original.")
                if actual is None:
                    exigir(valor is None, "Cuando el ID falta devuelve None, incluso en una lista vacía.")
                else:
                    exigir(valor == actual and valor is not actual, f"Devuelve una copia del registro con ID {n}. Busca también después del primer elemento.")
            elif nivel == 2:
                nueva = crear_tarea(n, "Leer", "alta", "T02")
                with patch.object(a, "consultar", wraps=a.consultar) as consulta:
                    salida = verificar_cambio(a.agregar, lote, nueva, antes if actual else antes+[nueva],
                                              "duplicada" if actual else "creada")
                    exigir(not lote or consulta.called, "Reutiliza consultar para detectar un ID ocupado.")
                exigir(actual is not None or salida[-1] is not nueva, "Agrega una copia de la tarea nueva.")
            elif nivel == 3:
                estado = "ausente" if actual is None else "ya hecha" if actual["completed"] else "completada"
                esperado = [completar(t) if t["id"] == n else t for t in antes]
                with patch.object(a, "completar", wraps=a.completar) as marcar:
                    lista = verificar_cambio(a.completar_por_id, lote, n, esperado, estado)
                    exigir(estado != "completada" or marcar.called, "Usa completar de la unidad 01 para cambiar el registro.")
                    exigir(all(t["completed"] is e["completed"] for t,e in zip(lista, esperado)), "Conserva valores booleanos.")
            else:
                verificar_cambio(a.eliminar_por_id, lote, n, [t for t in antes if t["id"] != n],
                                 "eliminada" if actual else "ausente")
    if nivel == 4:
        comprobar_sesion()


def comprobar_sesion():
    for tareas, alta, cambio, baja in [
        ([], "creada", "ausente", "ausente"),
        ([crear_tarea(31, "Notas", "alta"), crear_tarea(8, "Leer", "baja")], "creada", "completada", "ausente"),
        ([crear_tarea(42, "Original", "media"), completar(crear_tarea(31, "Leer", "media", "T03")),
          crear_tarea(27, "Leer", "alta")], "duplicada", "ya hecha", "eliminada"),
    ]:
        antes = deepcopy(tareas)
        esperadas = [completar(t) if t["id"] == 31 else t for t in antes if t["id"] != 27]
        if alta == "creada":
            esperadas.append(crear_tarea(42, "Repasar", "alta", "T01"))
        consulta = next((ficha(t) for t in esperadas if t["id"] == 31), "ausente")
        esperado = [f"Alta 42: {alta}", f"Completar 31: {cambio}", f"Eliminar 27: {baja}",
                    "Consulta 27: ausente", f"Consulta 31: {consulta}", f"Agenda: {[t['id'] for t in esperadas]}"]
        with patch.object(a, "agregar", wraps=a.agregar) as agregar, \
             patch.object(a, "completar_por_id", wraps=a.completar_por_id) as marcar, \
             patch.object(a, "eliminar_por_id", wraps=a.eliminar_por_id) as borrar, \
             patch.object(a, "consultar", wraps=a.consultar) as buscar, \
             patch.object(a, "ficha", wraps=a.ficha) as presentar, \
             patch.object(a, "crear_tarea", wraps=a.crear_tarea) as crear, \
             patch.object(a, "ids_en_orden", wraps=a.ids_en_orden) as ids:
            informe = a.sesion(tareas)
            exigir(all(f.called for f in (crear, agregar, marcar, borrar, ids)), "Usa las funciones del proyecto para construir la sesión.")
            registro = agregar.call_args.args[1] if len(agregar.call_args.args)>1 else agregar.call_args.kwargs["nueva"]
            exigir(registro == crear_tarea(42, "Repasar", "alta", "T01"), "Revisa los campos de la tarea 42.")
            for n in (27, 31):
                exigir(any((c.args[0] if c.args else c.kwargs.get("tareas")) == esperadas and
                           (c.args[1] if len(c.args)>1 else c.kwargs.get("identificador")) == n
                           for c in buscar.call_args_list), f"Consulta el ID {n} sobre la última versión.")
            exigir(consulta == "ausente" or presentar.called, "Presenta la tarea encontrada con ficha.")
        exigir(antes == tareas, "La sesión cambió la agenda inicial.")
        exigir(informe == esperado, f"Revisa cómo encadenas las operaciones. Para {antes!r} esperaba {esperado!r}.")
