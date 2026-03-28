"""
=============================================================
  ORGANIZADOR AUTOMÁTICO DE CARPETAS
  Autor  : Daniel Martínez
  GitHub : github.com/Dmnlabs-dev
  Desc   : Clasifica automáticamente los archivos de una
           carpeta (ej: Descargas) en subcarpetas por tipo.
=============================================================
"""

import os
import shutil
from datetime import datetime

# ── CONFIGURACIÓN ─────────────────────────────────────────
# Cambia esta ruta a la carpeta que quieres organizar
CARPETA_OBJETIVO = os.path.join(os.path.expanduser("~"), "Downloads")

# Diccionario: nombre de subcarpeta → extensiones que va ahí
CATEGORIAS = {
    "Imágenes"    : [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Videos"      : [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"],
    "Audio"       : [".mp3", ".wav", ".aac", ".flac", ".ogg", ".wma"],
    "Documentos"  : [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".odt"],
    "Código"      : [".py", ".js", ".html", ".css", ".java", ".c", ".cpp", ".json", ".xml", ".sh", ".bat"],
    "Comprimidos" : [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Ejecutables" : [".exe", ".msi", ".apk", ".dmg"],
    "Otros"       : []   # Aquí van los que no encajan en ninguna categoría
}

# ── FUNCIONES ─────────────────────────────────────────────

def obtener_categoria(extension):
    """Devuelve el nombre de la carpeta según la extensión del archivo."""
    for categoria, extensiones in CATEGORIAS.items():
        if extension.lower() in extensiones:
            return categoria
    return "Otros"


def organizar(carpeta):
    """Recorre la carpeta y mueve cada archivo a su subcarpeta correspondiente."""
    if not os.path.exists(carpeta):
        print(f"❌ La carpeta no existe: {carpeta}")
        return

    archivos = [f for f in os.listdir(carpeta) if os.path.isfile(os.path.join(carpeta, f))]

    if not archivos:
        print("📂 La carpeta ya está vacía o no tiene archivos sueltos.")
        return

    print(f"\n🗂️  Organizando: {carpeta}")
    print(f"📄 Archivos encontrados: {len(archivos)}\n")

    movidos   = 0
    omitidos  = 0
    log_lineas = []

    for nombre_archivo in archivos:
        _, extension = os.path.splitext(nombre_archivo)
        categoria    = obtener_categoria(extension)

        # Crear subcarpeta si no existe
        ruta_destino = os.path.join(carpeta, categoria)
        os.makedirs(ruta_destino, exist_ok=True)

        origen  = os.path.join(carpeta, nombre_archivo)
        destino = os.path.join(ruta_destino, nombre_archivo)

        # Si ya existe un archivo con el mismo nombre, agrega timestamp
        if os.path.exists(destino):
            ts      = datetime.now().strftime("%Y%m%d_%H%M%S")
            base, ext = os.path.splitext(nombre_archivo)
            destino = os.path.join(ruta_destino, f"{base}_{ts}{ext}")

        shutil.move(origen, destino)
        print(f"  ✅ {nombre_archivo}  →  {categoria}/")
        log_lineas.append(f"{datetime.now()} | {nombre_archivo} → {categoria}/")
        movidos += 1

    # Guardar log en la misma carpeta
    log_path = os.path.join(carpeta, "organizer_log.txt")
    with open(log_path, "a", encoding="utf-8") as log:
        log.write(f"\n{'='*50}\n")
        log.write(f"Sesión: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        log.write('\n'.join(log_lineas) + "\n")

    print(f"\n✅ Listo. {movidos} archivos organizados.")
    print(f"📋 Log guardado en: {log_path}\n")


# ── EJECUCIÓN ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 50)
    print("  ORGANIZADOR AUTOMÁTICO DE CARPETAS")
    print("  by Daniel Martínez | github.com/Dmnlabs-dev")
    print("=" * 50)

    print(f"\n📁 Carpeta objetivo: {CARPETA_OBJETIVO}")
    confirmar = input("¿Deseas organizar esta carpeta? (s/n): ").strip().lower()

    if confirmar == "s":
        organizar(CARPETA_OBJETIVO)
    else:
        print("\n⛔ Operación cancelada.")
