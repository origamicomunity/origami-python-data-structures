"""Comprobaciones locales de Python Data Structures · Unidades 01 a 06."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

BASE = Path(__file__).resolve().parent
REGISTRO = BASE / ".curso/resultados.json"
LABS = json.loads((BASE / "laboratorios.json").read_text(encoding="utf8"))
MODULOS = {"1": "tareas", "2": "colecciones", "3": "agenda", "4": "busqueda", "5": "relaciones", "6": "terminal"}
PASOS = {u: [f"{u}.1", f"{u}.2", f"{u}.3", u] for u in MODULOS}


def prueba(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def comprobar(k):
    from centro import tareas as t
    for identificador, titulo, prioridad, ref in [(41, "Leer", "alta", None), (9, "Probar", "media", "T02"), (72, "Revisar notas", "baja", "T03")]:
        argumentos = (identificador, titulo, prioridad)
        original = t.crear_tarea(*argumentos, ref) if ref else t.crear_tarea(*argumentos)
        meta = dict(id=identificador, title=titulo, priority=prioridad, completed=False, taller_id=ref)
        prueba(type(original) is dict and set(original)==set(meta), "Devuelve un diccionario con id, title, priority, completed y taller_id.")
        for campo, valor in meta.items():
            prueba(type(original[campo]) is type(valor) and original[campo]==valor, f"Revisa {campo}. Para {titulo} esperaba {valor!r}, recibí {original[campo]!r}.")
        otra = t.crear_tarea(88, titulo, "alta")
        prueba(original is not otra and original==meta, "Cada llamada necesita un diccionario independiente.")
        if k>=2:
            for fin in [True,False]:
                registro = dict(reversed(list(meta.items())))
                registro["completed"]=fin
                antes=registro.copy()
                esperado=f"#{identificador} | {titulo} | {prioridad} | {'Hecha' if fin else 'Pendiente'} | {ref or 'Sin taller'}"
                valor=t.ficha(registro)
                prueba(valor==esperado, f"Esperaba {esperado!r}. Recibí {valor!r}. Lee cada campo por su clave.")
                prueba(antes==registro,"ficha solo debe leer los datos.")
        if k>=3:
            nueva=t.completar(original)
            prueba(original==meta and nueva is not original,"El original cambió. Usa una copia antes de actualizar completed.")
            prueba(isinstance(nueva,dict) and nueva==dict(meta,completed=True) and nueva["completed"] is True, "Actualiza solo completed con el booleano True.")
    if k==4:
        esperado=["#27 | Leer | baja | Pendiente | Sin taller", "#14 | Leer | alta | Hecha | T01"]
        crear,completar,ficha=t.crear_tarea,t.completar,t.ficha
        for desplazamiento in [0,100]:
            registros=[]
            def registrar(*args,**kwargs):
                tarea=crear(*args,**kwargs)
                tarea["id"]+=desplazamiento
                registros.append((tarea,tarea.copy()))
                return tarea
            t.crear_tarea=registrar
            from unittest.mock import patch
            with patch.object(t,"completar",wraps=completar) as marcar, patch.object(t,"ficha",wraps=ficha) as mostrar:
                lineas=t.demostracion()
                prueba(len(registros)==2 and marcar.call_count==1 and mostrar.call_count==2,"Reutiliza crear_tarea dos veces, completar una y ficha para cada registro.")
            prueba(all(d==c for d,c in registros),"Conserva las dos tareas originales.")
            prueba(lineas==[s.replace("#27","#"+str(27+desplazamiento)).replace("#14","#"+str(14+desplazamiento)) for s in esperado],"Revisa el orden y usa los ID de los registros. Devuelve una lista de dos fichas, primero la pendiente.")
            t.crear_tarea=crear


SALIDA = """Entrada: [27, 14, 14, 31]
Aceptadas: [27, 14, 31]
Índices descartados: [2]
Revisar: [31]
#27 | Leer | baja | Pendiente | Sin taller
#14 | Leer | alta | Hecha | T01
#31 | Leer | media | Pendiente | T01"""


SALIDA_03 = """Alta 42: creada
Completar 31: completada
Eliminar 27: eliminada
Consulta 27: ausente
Consulta 31: #31 | Leer | media | Hecha | T01
Agenda: [14, 31, 42]"""


SALIDA_04 = """Agenda: [14, 31, 42, 63, 58, 49, 47, 52]
Pendientes: [63, 58, 49, 47]
Por prioridad: [49, 63, 47, 58]
ID 31: #31 | Leer | media | Hecha | T01
ID 27: ausente
ID 49: #49 | Leer notas | alta | Pendiente | T01"""
SALIDA_05 = """Cambio #47: vinculada
#49 | Leer notas | T01 · Python
#63 | Leer notas | T02 · Agentes
#47 | Leer guía | T03 · Datos
#58 | Leer | Sin taller
#71 | Leer temario | Revisar T99"""
SALIDAS = {"2": SALIDA, "3": SALIDA_03, "4": SALIDA_04, "5": SALIDA_05}


def ejecutar(args):
    try:
        r=subprocess.run([sys.executable,"-B",*args],cwd=BASE,capture_output=True,text=True,encoding="utf8",timeout=5,stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        raise ValueError("La ejecución tardó demasiado. Revisa si hay un bucle o un input pendiente.")
    if r.returncode:
        raise ValueError(r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "El programa terminó antes de tiempo.")
    return r.stdout.rstrip("\n")


def main(args):
    lab=len(args)==2 and args[0]=="lab" and args[1] in LABS
    unidad = args[0].split(".")[0] if args else ""
    pasos = PASOS.get(unidad, [])
    if not lab and (len(args)!=1 or args[0] not in pasos):
        print("Usa 1.1 a 1.3, 1, 2.1 a 2.3, 2, 3.1 a 3.3, 3, 4.1 a 4.3, 4, 5.1 a 5.3, 5, 6.1 a 6.3, 6 o lab seguido del nombre del ejercicio sin .py.")
        return 2
    ruta=BASE/("labs/"+args[1]+".py" if lab else f"centro/{MODULOS[unidad]}.py")
    if not ruta.is_file() or ruta.resolve()!=ruta:
        print("Revisa el archivo",ruta.name)
        return 1
    huella=hashlib.sha256(ruta.read_bytes()).hexdigest()
    datos=json.loads(REGISTRO.read_text()) if REGISTRO.exists() else {}
    dependencias = {}
    if not lab:
        for numero, modulo in MODULOS.items():
            if numero < unidad:
                anterior = BASE / f"centro/{modulo}.py"
                if not anterior.is_file() or anterior.resolve() != anterior:
                    print("Revisa el módulo anterior", anterior.name)
                    return 1
                dependencias[modulo] = hashlib.sha256(anterior.read_bytes()).hexdigest()
        if unidad == "6":
            for nombre in ("__main__", "__init__", "menu", "operaciones", "validaciones", "pruebas", "pruebas_agenda", "guia_entrega"):
                archivo = BASE / ("GUIA_ENTREGA.md" if nombre == "guia_entrega" else f"centro/{nombre}.py")
                if archivo.resolve() != archivo or not archivo.is_file():
                    print("Revisa el archivo de entrega", archivo.name)
                    return 1
                dependencias[nombre] = hashlib.sha256(archivo.read_bytes()).hexdigest()
    def guardar(clave,error=""):
        datos[clave]=dict(ok=not error,huella=huella,dependencias=dependencias,intentos=datos.get(clave,{}).get("intentos",0)+1,pendientes=[error] if error else [])
    fallo=""
    if lab:
        clave="lab-"+args[1]
        try:
            esperado=LABS[args[1]]
            resultado=ejecutar([str(ruta)])
            prueba(resultado==esperado, f"Esperaba {esperado!r}. Recibí {resultado!r}.")
        except ValueError as e:
            fallo=str(e)
        guardar(clave,fallo)
    else:
        clave=args[0]
        nivel=pasos.index(clave)+1
        for i in range(1,nivel+1):
            try:
                if unidad != "1":
                    if i==4:
                        ejecutar(["-m","centro.pruebas"])
                        ejecutar(["-c","from comprobar import comprobar; comprobar(4)"])
                        for numero in range(2, int(unidad)):
                            anterior = MODULOS[str(numero)]
                            ejecutar(["-c", f"from comprobar_{anterior} import comprobar; comprobar(4)"])
                            prueba(ejecutar(["-m", "centro."+anterior]) == SALIDAS[str(numero)],
                                   f"Revisa la entrega de la unidad {numero:02d}.")
                    modulo = MODULOS[unidad]
                    prueba(ejecutar(["-c", f"from comprobar_{modulo} import comprobar; comprobar({i}); print('OK')"])=="OK",
                           "Devuelve los resultados sin imprimir dentro de las funciones.")
                    if i==4 and unidad=="6":
                        archivo = ejecutar(["-c", "from comprobar_terminal import empaquetar; print(empaquetar())"])
                        print("Entrega verificada en una carpeta limpia:", archivo)
                    elif i==4:
                        prueba(ejecutar(["-m","centro."+modulo])==SALIDAS[unidad], "Comprueba la salida completa del módulo de la misión.")
                    guardar(pasos[i-1])
                    continue
                if i==4:
                    ejecutar(["-m","centro.pruebas"])
                    prueba(ejecutar(["-c","from centro.operaciones import convertir; print(convertir(25))"])=="77.0","Revisa la conversión de Foundations II. Debe dar 77.0.")
                prueba(ejecutar(["-c",f"from comprobar import comprobar; comprobar({i}); print('OK')"])=="OK","Al importar o llamar tus funciones no debe imprimirse nada. Usa return.")
                if i==4:
                    prueba(ejecutar(["-m","centro.tareas"])=="#27 | Leer | baja | Pendiente | Sin taller\n#14 | Leer | alta | Hecha | T01","Revisa el bloque de ejecución al pie de tareas.py.")
            except ValueError as e:
                fallo=f"{pasos[i-1]} · {e}"
            guardar(pasos[i-1],fallo)
            if fallo:
                if pasos[i-1]!=clave:
                    guardar(clave,fallo)
                break
    REGISTRO.parent.mkdir(exist_ok=True)
    temporal=REGISTRO.with_suffix(".tmp")
    temporal.write_text(json.dumps(datos),encoding="utf8")
    temporal.replace(REGISTRO)
    print(fallo or f"✓ {clave} · Superado")
    return int(bool(fallo))


if __name__=="__main__":
    sys.exit(main(sys.argv[1:]))
