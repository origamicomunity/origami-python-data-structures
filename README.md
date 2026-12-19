# Python Data Structures · Unidades 01 a 06

[Guía de la unidad](https://origami-agent-playground.vercel.app/#/estructuras/01/teoria) · [Práctica](https://origami-agent-playground.vercel.app/#/estructuras/01/practica) · [Repaso](https://origami-agent-playground.vercel.app/#/estructuras/01/repaso)

En **Smart Task Manager** vas a distinguir dos tareas con el mismo título, invertir su orden y completar solo una. El proyecto amplía tu Python Command Center de Foundations II. El menú conserva sus cinco opciones hasta la unidad 06.

## Prepara una copia

Necesitas Python 3.11 o posterior. En Windows sustituye `python3` por `py -3`. Usa la biblioteca estándar de Python.

    git clone https://github.com/origamicomunity/origami-python-data-structures.git estructuras-01
    cd estructuras-01

También puedes extraer el ZIP de la guía. Elige un solo método y abre la carpeta que contiene `centro`, `labs` y `comprobar.py`.

Si tienes tu entrega de Foundations II, extrae su ZIP aparte y copia los seis archivos `.py` de `entrega/centro` a `centro` en esta copia nueva. Conserva `centro/tareas.py` y tu entrega original. Si prefieres usar la terminal incluida, ya puedes empezar.

## Terminal 1 · Verifica tu base y conecta la guía

    python3 -m centro.pruebas
    python3 -m centro

Escribe Ana, 3, 25 y 5, una respuesta por línea. Comprueba que aparece 77.0 y que el programa termina. Luego ejecuta el servidor y deja la terminal abierta.

    python3 visualizer/server.py

Abre el enlace privado o pega el código en la sección de práctica. Si usas el frontend local, añade `--origen http://127.0.0.1:5187` con el puerto que corresponda. Detén el servidor con Ctrl+C. Si compartiste tu código por accidente, reinicia con `--nuevo-token`. No compartas la carpeta `.curso`.

## Terminal 2 · Tres retos y una misión

Edita `centro/tareas.py` en la misma carpeta. Reemplaza cada `raise NotImplementedError` por tu código y guarda antes de comprobar. Conserva las marcas TODO y las funciones anteriores.

| Paso | Objetivo | Comprobación |
| --- | --- | --- |
| 1.1 | Crear un diccionario independiente por tarea | `python3 comprobar.py 1.1` |
| 1.2 | Devolver la ficha legible de la tarea | `python3 comprobar.py 1.2` |
| 1.3 | Completar una copia sin cambiar el original | `python3 comprobar.py 1.3` |
| Misión | Mostrar las dos tareas llamadas Leer | `python3 -m centro.tareas` y luego `python3 comprobar.py 1` |

Cada registro incluye `id` (entero), `title` (texto), `priority` (alta, media o baja), `completed` (booleano) y `taller_id` (texto o None).

## Laboratorios opcionales

Edita el archivo de la consigna y compruébalo en la segunda terminal.

    python3 labs/01.1.py
    python3 comprobar.py lab 01.1

Sustituye `01.1` por el número del laboratorio hasta `01.8` o por `extra01` para el desafío de transferencia.

## Unidad 02 · Colecciones e identidad

Continúa en la misma carpeta y conserva el trabajo de la unidad 01. Si ya tienes `centro/colecciones.py`, no necesitas otra descarga. Si vienes de la primera edición, usa la copia de la unidad 02 que ofrece la guía y lleva tus archivos de `centro` a esa copia sin sustituir `colecciones.py`. Guarda tu carpeta original.

Comprueba tu punto de partida con `python3 comprobar.py 1`. Reinicia el servidor desde la carpeta actualizada con `python3 visualizer/server.py --unidad 02`. Para una vista previa local añade `--origen` seguido de la dirección de la guía sin la ruta.

Edita **centro/colecciones.py**. Trabaja con las tareas originales, sin cambiar el menú.

| Paso | Objetivo | Comprobación |
| --- | --- | --- |
| 2.1 | Conservar el orden y las repeticiones de los ID | `python3 comprobar.py 2.1` |
| 2.2 | Formar la tupla de taller y título | `python3 comprobar.py 2.2` |
| 2.3 | Descartar reenvíos y marcar coincidencias para revisión | `python3 comprobar.py 2.3` |
| Misión | Generar un informe reutilizando las fichas | `python3 -m centro.colecciones` y luego `python3 comprobar.py 2` |

Los laboratorios usan `python3 comprobar.py lab 02.1` hasta `02.8` y `extra02`. El informe se genera en memoria. Conserva las funciones para la unidad 03.

## Unidad 03 · Operaciones sobre tareas

Continúa con la lista de aceptadas de la unidad 02. Si no tienes `centro/agenda.py`, descarga la base de la unidad 03 desde la práctica y extráela en una carpeta nueva. Para usar tus soluciones anteriores lleva allí tus archivos de `centro` sin sustituir `agenda.py`. La descarga también incluye las versiones de referencia de las unidades 01 y 02.

En la primera terminal verifica la base y conecta la guía. Para una vista local añade `--origen` seguido de la dirección del frontend sin la ruta.

    python3 comprobar.py 1
    python3 comprobar.py 2
    python3 visualizer/server.py --unidad 03

En la segunda terminal trabaja en **centro/agenda.py**. Conserva el lote inicial y usa el ID para distinguir las tres lecturas.

| Paso | Objetivo | Comprobación |
| --- | --- | --- |
| 3.1 | Consultar una copia o devolver None | `python3 comprobar.py 3.1` |
| 3.2 | Agregar sin duplicar el ID | `python3 comprobar.py 3.2` |
| 3.3 | Completar y distinguir un reintento de un ID ausente | `python3 comprobar.py 3.3` |
| Misión | Eliminar por ID y encadenar los cambios en una sesión | `python3 -m centro.agenda` y luego `python3 comprobar.py 3` |

Para los laboratorios ejecuta `python3 comprobar.py lab 03.1` hasta `03.8` o `extra03`. La agenda vive en memoria y el menú original se conserva.

## Unidad 04 · Buscar y ordenar

Edita **centro/busqueda.py**. El ejemplo reconstruye la agenda de la unidad 03 con tus funciones y añade cinco tareas. Si no tienes este módulo, extrae el ZIP de la unidad 04 en una carpeta nueva. Puedes copiar allí tus módulos anteriores dentro de `centro`, conservando `busqueda.py`. La descarga incluye una base de referencia hasta la unidad 03.

Desde la carpeta de la nueva versión comprueba la entrega previa y deja abierto el servidor. Si usas el frontend local añade `--origen` con su dirección sin la ruta.

    python3 comprobar.py 3
    python3 visualizer/server.py --unidad 04

| Paso | Objetivo | Comprobación |
| --- | --- | --- |
| 4.1 | Filtrar pendientes por parte del título | `python3 comprobar.py 4.1` |
| 4.2 | Ordenar por prioridad y desempatar por título e ID | `python3 comprobar.py 4.2` |
| 4.3 | Construir un índice por ID de la agenda completa | `python3 comprobar.py 4.3` |
| Misión | Preparar la vista y consultar por dos caminos | `python3 -m centro.busqueda` y luego `python3 comprobar.py 4` |

Los ejercicios opcionales se comprueban con `python3 comprobar.py lab 04.1` hasta `04.8` o `extra04`. Conserva tu agenda y el orden de entrada. Solo cambia la vista que preparas para la persona que consulta.

## Unidad 05 · Datos relacionados

En **centro/relaciones.py** vas a conectar la agenda de la 04 con cuatro talleres ficticios en memoria. Una tarea puede tener una referencia válida, no pertenecer a ningún taller o conservar un código que debes revisar.

Si vienes de una edición anterior, extrae la descarga de la unidad 05 en otra carpeta. Puedes usar la base incluida o llevar tus módulos anteriores a `centro` conservando el nuevo `relaciones.py`. Mantén los comprobadores y el servidor de la descarga nueva.

    python3 comprobar.py 4
    python3 visualizer/server.py --unidad 05

Si usas el frontend local añade `--origen` y la dirección sin la ruta. Deja el servidor abierto y trabaja en otra terminal junto a comprobar.py.

| Paso | Objetivo | Comprobación |
| --- | --- | --- |
| 5.1 | Resolver una referencia y distinguir sus tres estados | `python3 comprobar.py 5.1` |
| 5.2 | Vincular o desvincular sin perder el vínculo anterior ante un error | `python3 comprobar.py 5.2` |
| 5.3 | Mostrar el nombre vigente o explicar la ausencia | `python3 comprobar.py 5.3` |
| Misión | Asignar la lectura 47 al taller T03 y preparar el informe | `python3 -m centro.relaciones` y luego `python3 comprobar.py 5` |

Comprueba los laboratorios con `python3 comprobar.py lab 05.1` hasta `05.8` o `extra05`. Conserva las funciones para la integración de la agenda en la unidad 06.

## Unidad 06 · Una agenda dentro de la terminal

Abre una copia del proyecto y conserva tu entrega de la 05. Si vienes del ZIP de la unidad 06 puedes usar sus cinco módulos de referencia o reemplazar tareas.py, colecciones.py, agenda.py, busqueda.py y relaciones.py por tus soluciones. Mantén el nuevo terminal.py, pruebas_agenda.py y los comprobadores. Si traes tu propio __main__.py, incorpora las tres zonas 6.3 en los lugares indicados en la guía. El menú inicial sigue teniendo cinco opciones hasta que hagas el reto 6.3.

    python3 comprobar.py 5
    python3 visualizer/server.py --unidad 06

Para el frontend local añade --origen y la dirección de la guía sin la ruta. Abre una segunda terminal en la misma carpeta.

| Paso | Archivo y objetivo | Comprobación |
| --- | --- | --- |
| 6.1 | centro/terminal.py · validar y crear una tarea | python3 comprobar.py 6.1 |
| 6.2 | centro/terminal.py · presentar las pendientes por prioridad | python3 comprobar.py 6.2 |
| 6.3 | centro/__main__.py · añadir la opción 6 y conservar la sesión | python3 comprobar.py 6.3 |
| Misión | centro/terminal.py · listar por taller y probar la entrega | python3 comprobar.py 6 |

Prueba la sesión de GUIA_ENTREGA.md con python3 -m centro. En la agenda, 0 vuelve al menú principal y allí 5 cierra el programa. Al reiniciar se pierden los datos de la sesión. Los laboratorios opcionales se comprueban con python3 comprobar.py lab 06.1 hasta 06.8 y extra06.

Cuando apruebes la misión, el comprobador generará smart-task-manager.zip junto a comprobar.py sin sobrescribir entregas anteriores. Extrae la copia más reciente en otra carpeta y sigue entrega/README.md sin el servidor. Conserva esa versión para el curso de persistencia.
