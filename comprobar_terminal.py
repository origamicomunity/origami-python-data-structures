"""Unidad 06. Comprueba funciones, sesiones completas y una entrega independiente."""
from copy import deepcopy
from io import BytesIO
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile, ZIP_DEFLATED

from centro import terminal as t
from centro.tareas import crear_tarea
from centro.agenda import completar_por_id
from centro.busqueda import indexar
from centro.relaciones import talleres_de_prueba

BASE = Path(__file__).resolve().parent
ARCHIVOS = ("__init__", "__main__", "menu", "operaciones", "validaciones", "pruebas",
            "tareas", "colecciones", "agenda", "busqueda", "relaciones", "terminal", "pruebas_agenda")


def exigir(ok, mensaje):
    if not ok:
        raise ValueError(mensaje)


def comprobar_alta(catalogo):
    inicial = [crear_tarea(3, "Leer", "alta", "T01")]
    casos = [
        ((" 0 ", "  Leer  ", " MeDia ", " T02 "), "creada", crear_tarea(0, "Leer", "media", "T02")),
        (("81", "Ver | guía", "baja", "   "), "creada", crear_tarea(81, "Ver | guía", "baja")),
        (("33", "A", "alta", "X9"), "creada", crear_tarea(33, "A", "alta", "X9")),
        (("3", "Otra", "baja", ""), "duplicada", None),
        (("x", "A", "alta", ""), "ID inválido", None),
        (("-2", "A", "alta", ""), "ID inválido", None),
        (("7", "  ", "alta", ""), "título vacío", None),
        (("7", "A", "urgente", ""), "prioridad inválida", None),
        (("7", "A", "alta", "t01"), "taller desconocido", None),
        (("7", "A", "alta", "T99"), "taller desconocido", None),
    ]
    for datos, estado, nueva in casos:
        antes = deepcopy((inicial, catalogo))
        with patch.object(t, "vincular", wraps=t.vincular) as vinculo, \
             patch.object(t, "agregar", wraps=t.agregar) as agregar, \
             patch.object(t, "crear_tarea", wraps=t.crear_tarea) as crear:
            resultado = t.alta(inicial, *datos, catalogo)
        exigir(isinstance(resultado, tuple) and len(resultado) == 2, "Devuelve (agenda, estado).")
        lista, valor = resultado
        exigir(valor == estado, f"Para {datos!r} esperaba el estado {estado!r}. Recibí {valor!r}.")
        exigir(lista == antes[0] + ([nueva] if nueva else []), "Revisa los campos de la tarea o el rechazo del alta.")
        exigir((inicial, catalogo) == antes, "No cambies la agenda ni el catálogo de entrada.")
        if nueva:
            exigir(crear.called and vinculo.called and agregar.called, "Usa crear_tarea, vincular y agregar en el alta.")


def comprobar_vista(catalogo, por_taller):
    tareas = [crear_tarea(3, "Leer", "media", "X9"), crear_tarea(7, "Leer", "alta", "T01"),
              crear_tarea(0, "Leer", "alta", "X9"), crear_tarea(9, "Leer", "baja"),
              crear_tarea(2, "Leer", "alta", "T01"), crear_tarea(1, "Ver", "alta", "Z5")]
    tareas, _ = completar_por_id(tareas, 2)
    for lista in [tareas, tareas[::-1], [], [tareas[4]]]:
        for codigo in (["X9", "T01", "T02"] if por_taller else [None]):
            originales = deepcopy((lista, catalogo))
            esperadas = ["#0 | Leer | X9 · Python | alta", "#7 | Leer | T01 · Python | alta",
                         "#1 | Ver | Revisar Z5 | alta", "#3 | Leer | X9 · Python | media",
                         "#9 | Leer | Sin taller | baja"] if len(lista) == 6 else []
            if por_taller:
                esperadas = [s for s in esperadas if f"| {codigo} ·" in s]
                with patch.object(t, "listar", wraps=t.listar) as listado:
                    salida = t.por_taller(lista, codigo, catalogo)
                exigir(not esperadas or listado.called, "Reutiliza listar para preparar la vista del taller.")
            else:
                with patch.object(t, "pendientes", wraps=t.pendientes) as filtrar, \
                     patch.object(t, "ordenar", wraps=t.ordenar) as ordenar, \
                     patch.object(t, "describir", wraps=t.describir) as describir:
                    salida = t.listar(lista, catalogo)
                exigir(not esperadas or (filtrar.called and ordenar.called and describir.called),
                       "Compón pendientes, ordenar y describir para generar las líneas.")
            exigir((lista, catalogo) == originales, "Consultar una vista no debe modificar la agenda ni los talleres.")
            exigir(salida == esperadas, f"Revisa la vista de {codigo or 'todas las pendientes'}. Esperaba {esperadas!r}, recibí {salida!r}.")


def programa(carpeta, entradas, modulo="centro"):
    try:
        r = subprocess.run([sys.executable, "-B", "-X", "utf8", "-m", modulo], cwd=carpeta,
                           input="\n".join(entradas) + "\n", text=True, encoding="utf8",
                           capture_output=True, timeout=3)
    except subprocess.TimeoutExpired:
        raise ValueError("La sesión no termina. Comprueba 0 para volver y 5 para salir.") from None
    if r.returncode:
        motivo = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "Ejecución incompleta."
        raise ValueError(f"Revisa python -m {modulo} y la conexión del menú. {motivo}")
    return r.stdout


def comprobar_sesion(carpeta, final):
    base = programa(carpeta, ["Ana", "1", "2", "8", "2", "3", "25", "4", "5"])
    for texto in ("5. Salir", "6. Agenda", "Hola, Ana.", "Suma: 10", "Fahrenheit: 77.0",
                  "Acciones: 4", "Última: Consultar información"):
        exigir(texto in base, f"Conserva las cinco opciones y añade Agenda al final. Falta {texto!r}.")
    acciones = ["N", "47", "Leer guía", "media", "T03", "N", "63", "Leer notas", "alta", "T02",
                "N", "49", "Leer notas", "alta", "T01", "P", "C", "49", "0", "3", "25", "6", "V", "49", "P"]
    if final:
        acciones += ["T", "T02", "T", "T01", "P"]
    salida = programa(carpeta, ["Ana", "6", *acciones, "0", "5"])
    a = "#49 | Leer notas | T01 · Python | alta"
    b = "#63 | Leer notas | T02 · Agentes | alta"
    c = "#47 | Leer guía | T03 · Datos | media"
    exigir(salida.count("Alta: creada") == 3 and "\n".join([a, b, c]) in salida,
           "Crea tres tareas y ordénalas. Las dos llamadas Leer notas deben conservar su ID.")
    exigir("Completar #49: completada" in salida and "#49 | Leer notas | alta | Hecha | T01" in salida
           and a not in salida.split("Completar #49: completada")[-1] and "Fahrenheit: 77.0" in salida,
           "Al volver con 6 debe seguir hecha la 49. Crea la lista antes del while y recoge el retorno de abrir_agenda.")
    exigir("Acciones: 3" in salida and "Última: Agenda" in salida, "Cada visita a Agenda cuenta una vez en el historial.")
    vistas = [s.removeprefix("Taller: ").split("\n\n")[0] for s in salida.split("Agenda: ")[1:]]
    esperado = [b+"\n"+c, b, "Sin pendientes.", b+"\n"+c] if final else [b+"\n"+c]
    exigir(vistas[-len(esperado)-1:-1] == esperado, "Comprueba las pendientes tras volver, filtrar y consultar otra vez.")
    reinicio = programa(carpeta, ["Sol", "6", "P", "N", "abc", "X", "baja", "", "N", "0", "Sol", "baja", "",
                                   "C", "a", "V", "0", "E", "0", "P", "0", "5"])
    exigir(reinicio.count("Sin pendientes.") == 2 and "Alta: ID inválido" in reinicio
           and "#0 | Sol | baja | Pendiente | Sin taller" in reinicio and "Eliminar #0: eliminada" in reinicio,
           "Reinicia sin tareas y permite corregir entradas inválidas. El ID 0 es válido.")


def comprobar(nivel):
    catalogo = indexar(talleres_de_prueba())
    catalogo["X9"] = {"id": "X9", "nombre": "Python"}
    if nivel == 1:
        comprobar_alta(catalogo)
    elif nivel == 2:
        comprobar_vista(catalogo, False)
    elif nivel == 3:
        comprobar_sesion(BASE, False)
    elif nivel == 4:
        comprobar_vista(catalogo, True)
        comprobar_sesion(BASE, True)


def empaquetar():
    """Exporta solo fuentes y guía, después de probarlas en una carpeta limpia."""
    paquete = BytesIO()
    with ZipFile(paquete, "w", ZIP_DEFLATED) as z:
        archivos = {f"centro/{m}.py": f"centro/{m}.py" for m in ARCHIVOS}
        archivos["GUIA_ENTREGA.md"] = "README.md"
        for nombre, destino in archivos.items():
            ruta = BASE / nombre
            exigir(ruta.is_file() and ruta.resolve() == ruta, f"Revisa {nombre}. Se necesita el archivo original.")
            z.writestr("entrega/" + destino, ruta.read_bytes())
    with TemporaryDirectory() as tmp:
        with ZipFile(paquete) as z:
            z.extractall(tmp)
        carpeta = Path(tmp) / "entrega"
        programa(carpeta, [], "centro.pruebas")
        programa(carpeta, [], "centro.pruebas_agenda")
        comprobar_sesion(carpeta, True)
    for numero in range(1, 10001):
        sufijo = "" if numero == 1 else f"-{numero}"
        destino = BASE / f"smart-task-manager{sufijo}.zip"
        try:
            with destino.open("xb") as f:
                f.write(paquete.getvalue())
            return destino.name
        except FileExistsError:
            continue
    raise ValueError("Guarda tus entregas anteriores en otra carpeta.")
