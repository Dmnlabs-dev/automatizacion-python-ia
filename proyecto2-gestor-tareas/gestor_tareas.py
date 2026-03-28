"""
=============================================================
  GESTOR DE TAREAS POR CONSOLA
  Autor  : Daniel Martínez
  GitHub : github.com/Dmnlabs-dev
  Desc   : Lista de tareas con prioridades guardada en un
           archivo JSON local. Sin internet, sin apps.
=============================================================
"""

import json
import os
from datetime import datetime

# ── CONFIGURACIÓN ─────────────────────────────────────────
ARCHIVO_TAREAS = "tareas.json"   # El archivo donde se guardan las tareas

PRIORIDADES = {
    "1": "🔴 Alta",
    "2": "🟡 Media",
    "3": "🟢 Baja"
}

# ── FUNCIONES DE DATOS ────────────────────────────────────

def cargar_tareas():
    """Carga las tareas desde el archivo JSON. Si no existe, devuelve lista vacía."""
    if os.path.exists(ARCHIVO_TAREAS):
        with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def guardar_tareas(tareas):
    """Guarda la lista de tareas en el archivo JSON."""
    with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as f:
        json.dump(tareas, f, ensure_ascii=False, indent=2)


# ── FUNCIONES DE MENÚ ─────────────────────────────────────

def mostrar_tareas(tareas):
    """Muestra todas las tareas en la consola, ordenadas por prioridad."""
    print("\n" + "=" * 55)
    print("  📋 MIS TAREAS")
    print("=" * 55)

    if not tareas:
        print("  (No hay tareas registradas)")
    else:
        # Ordenar: Alta → Media → Baja → Completadas al final
        orden = {"🔴 Alta": 0, "🟡 Media": 1, "🟢 Baja": 2}
        tareas_ord = sorted(
            tareas,
            key=lambda t: (t["completada"], orden.get(t["prioridad"], 3))
        )
        for i, tarea in enumerate(tareas_ord, 1):
            estado  = "✅" if tarea["completada"] else "⬜"
            nombre  = tarea["nombre"]
            prio    = tarea["prioridad"]
            fecha   = tarea["fecha"]
            idx     = tarea["id"]
            print(f"  [{idx}] {estado} {prio} — {nombre}  ({fecha})")

    print("=" * 55)


def agregar_tarea(tareas):
    """Pide nombre y prioridad, crea una nueva tarea y la guarda."""
    print("\n➕ NUEVA TAREA")
    nombre = input("  Nombre de la tarea: ").strip()
    if not nombre:
        print("  ⚠️  El nombre no puede estar vacío.")
        return

    print("  Prioridad:")
    for k, v in PRIORIDADES.items():
        print(f"    {k}) {v}")
    opcion = input("  Elige (1/2/3): ").strip()
    prioridad = PRIORIDADES.get(opcion, "🟢 Baja")

    nueva = {
        "id"        : len(tareas) + 1,
        "nombre"    : nombre,
        "prioridad" : prioridad,
        "completada": False,
        "fecha"     : datetime.now().strftime("%d/%m/%Y")
    }
    tareas.append(nueva)
    guardar_tareas(tareas)
    print(f"\n  ✅ Tarea '{nombre}' agregada con prioridad {prioridad}.")


def completar_tarea(tareas):
    """Marca una tarea como completada por su ID."""
    mostrar_tareas(tareas)
    try:
        idx = int(input("\n  ID de la tarea a completar: "))
        tarea = next((t for t in tareas if t["id"] == idx), None)
        if tarea:
            tarea["completada"] = True
            guardar_tareas(tareas)
            print(f"  ✅ '{tarea['nombre']}' marcada como completada.")
        else:
            print("  ⚠️  ID no encontrado.")
    except ValueError:
        print("  ⚠️  Ingresa un número válido.")


def eliminar_tarea(tareas):
    """Elimina una tarea por su ID."""
    mostrar_tareas(tareas)
    try:
        idx = int(input("\n  ID de la tarea a eliminar: "))
        tarea = next((t for t in tareas if t["id"] == idx), None)
        if tarea:
            tareas.remove(tarea)
            # Reasignar IDs para mantener orden
            for i, t in enumerate(tareas, 1):
                t["id"] = i
            guardar_tareas(tareas)
            print(f"  🗑️  '{tarea['nombre']}' eliminada.")
        else:
            print("  ⚠️  ID no encontrado.")
    except ValueError:
        print("  ⚠️  Ingresa un número válido.")


def limpiar_completadas(tareas):
    """Elimina todas las tareas marcadas como completadas."""
    antes = len(tareas)
    tareas[:] = [t for t in tareas if not t["completada"]]
    for i, t in enumerate(tareas, 1):
        t["id"] = i
    guardar_tareas(tareas)
    eliminadas = antes - len(tareas)
    print(f"\n  🧹 {eliminadas} tarea(s) completada(s) eliminada(s).")


# ── MENÚ PRINCIPAL ─────────────────────────────────────────

def menu():
    tareas = cargar_tareas()

    while True:
        print("\n" + "=" * 55)
        print("  🗂️  GESTOR DE TAREAS | by Daniel Martínez")
        print("=" * 55)
        print("  1) Ver tareas")
        print("  2) Agregar tarea")
        print("  3) Marcar como completada")
        print("  4) Eliminar tarea")
        print("  5) Limpiar completadas")
        print("  0) Salir")
        print("=" * 55)

        opcion = input("  Elige una opción: ").strip()

        if   opcion == "1": mostrar_tareas(tareas)
        elif opcion == "2": agregar_tarea(tareas)
        elif opcion == "3": completar_tarea(tareas)
        elif opcion == "4": eliminar_tarea(tareas)
        elif opcion == "5": limpiar_completadas(tareas)
        elif opcion == "0":
            print("\n  👋 ¡Hasta luego!\n")
            break
        else:
            print("  ⚠️  Opción inválida, intenta de nuevo.")


# ── EJECUCIÓN ─────────────────────────────────────────────
if __name__ == "__main__":
    menu()
