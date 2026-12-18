"""Casos de prueba para la relación opcional entre tareas y talleres."""
from copy import deepcopy
from unittest.mock import patch

from centro import relaciones as r
from centro.tareas import crear_tarea, completar
from centro.busqueda import pendientes, ordenar


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def par(valor):
    exigir(isinstance(valor, tuple) and len(valor) == 2, "Devuelve una tupla de dos elementos.")
    return valor


def detalle(t, catalogo):
    codigo = t["taller_id"]
    if codigo is None:
        texto = "Sin taller"
    elif codigo in catalogo:
        texto = f"{codigo} · {catalogo[codigo]['nombre']}"
    else:
        texto = f"Revisar {codigo}"
    return f"#{t['id']} | {t['title']} | {texto}"


def comprobar(nivel):
    talleres = [{"id": "A7", "nombre": "Robótica", "cupos": 0},
                {"id": "B4", "nombre": "Robótica", "cupos": 3}]
    catalogo = {t["id"]: t for t in talleres}
    tareas = [crear_tarea(0, "Leer", "media", "A7"), crear_tarea(55, "Leer", "alta"),
              crear_tarea(3, "Releer guía", "baja", "X9"), crear_tarea(14, "Ensayar", "alta", "B4"),
              completar(crear_tarea(6, "Leer", "alta", "A7"))]
    if nivel == 4:
        comprobar_informe(tareas, talleres)
        return
    for indice in [catalogo, {}, {"A7": {"id": "A7", "nombre": "Ciencia"}}]:
        for t in tareas:
            antes, original = deepcopy(t), deepcopy(indice)
            ref = t["taller_id"]
            if nivel == 1:
                estado, dato = par(r.resolver(t, indice))
                esperado = "sin taller" if ref is None else "vinculada" if ref in indice else "desconocida"
                exigir(estado == esperado, f"Para {ref!r} con {list(indice)} esperaba el estado {esperado!r}.")
                exigir(dato == indice.get(ref), "Devuelve el registro completo del taller conocido y None en los demás casos.")
                exigir(dato is None or dato is not indice[ref], "Devuelve una copia del taller para proteger el catálogo.")
            elif nivel == 2:
                for codigo in ["B4", "A7", "X9", None, "a7"]:
                    nueva, estado = par(r.vincular(t, codigo, indice))
                    esperado = "sin taller" if codigo is None else "vinculada" if codigo in indice else "desconocida"
                    destino = ref if esperado == "desconocida" else codigo
                    exigir(estado == esperado, f"Para el pedido {codigo!r} esperaba {esperado!r}.")
                    exigir(nueva == dict(antes, taller_id=destino) and nueva is not t,
                           f"Devuelve una copia con taller_id igual a {destino!r}. Conserva todos los demás campos.")
                    exigir((t, indice) == (antes, original), "No cambies la tarea recibida ni el catálogo.")
            else:
                with patch.object(r, "resolver", wraps=r.resolver) as buscar:
                    linea = r.describir(t, indice)
                    exigir(buscar.called, "Reutiliza resolver para conocer el estado de la referencia.")
                exigir(linea == detalle(antes, original), f"Esperaba {detalle(antes, original)!r}. Recibí {linea!r}.")
            exigir((t, indice) == (antes, original), "Conserva intactos los datos recibidos.")


def comprobar_informe(tareas, talleres):
    casos = [(tareas, talleres, 0, "B4"), (tareas[::-1], talleres, 0, "X9"),
             (tareas, talleres, 55, "A7"), (tareas, talleres, 3, None),
             (tareas, talleres, 6, "B4"), (tareas, talleres, 14, None),
             (tareas, [], 0, "B4"), (tareas, talleres, 99, "A7"),
             ([], talleres, 1, None), ([tareas[-1]], talleres, 6, None)]
    for lista, registros, n, codigo in casos:
        antes = deepcopy((lista, registros))
        copia = deepcopy(lista)
        catalogo = {t["id"]: t for t in registros}
        estado = "ausente"
        for t in copia:
            if t["id"] == n:
                estado = "sin taller" if codigo is None else "vinculada" if codigo in catalogo else "desconocida"
                if estado != "desconocida":
                    t["taller_id"] = codigo
        lecturas = ordenar(pendientes(copia, "leer"))
        esperado = [f"Cambio #{n}: {estado}"] + [detalle(t, catalogo) for t in lecturas]
        with patch.object(r, "indexar", wraps=r.indexar) as indexar, \
             patch.object(r, "vincular", wraps=r.vincular) as vincular, \
             patch.object(r, "describir", wraps=r.describir) as describir, \
             patch.object(r, "pendientes", wraps=r.pendientes) as filtrar, \
             patch.object(r, "ordenar", wraps=r.ordenar) as ordenar_vista:
            salida = r.informe(lista, registros, n, codigo)
        exigir((lista, registros) == antes, "El informe modificó la agenda o la lista de talleres.")
        exigir(salida == esperado, f"Para #{n} y {codigo!r} esperaba {esperado!r}. Recibí {salida!r}.")
        if lista and registros:
            exigir(indexar.call_count == 1, "Reutiliza indexar una sola vez para preparar el catálogo.")
            exigir(estado == "ausente" or vincular.called, "Usa vincular antes de filtrar las lecturas.")
            exigir(not lecturas or (filtrar.called and ordenar_vista.called and describir.called),
                   "Reutiliza pendientes, ordenar y describir para presentar las lecturas.")
