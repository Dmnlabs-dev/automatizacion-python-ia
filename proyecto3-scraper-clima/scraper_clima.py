"""
=============================================================
  SCRAPER DE CLIMA CON HISTORIAL CSV
  Autor  : Daniel Martínez
  GitHub : github.com/Dmnlabs-dev
  Desc   : Consulta el clima actual de cualquier ciudad
           usando la API gratuita de Open-Meteo y guarda
           el historial en un archivo CSV automáticamente.
           No requiere API key.
=============================================================
"""

import requests
import csv
import os
from datetime import datetime

# ── CONFIGURACIÓN ─────────────────────────────────────────
ARCHIVO_HISTORIAL = "historial_clima.csv"

# API gratuita de geocodificación (convierte ciudad → coordenadas)
URL_GEO    = "https://geocoding-api.open-meteo.com/v1/search"
# API gratuita de clima (no requiere registro ni API key)
URL_CLIMA  = "https://api.open-meteo.com/v1/forecast"

# ── FUNCIONES ─────────────────────────────────────────────

def obtener_coordenadas(ciudad):
    """
    Busca las coordenadas (latitud y longitud) de una ciudad.
    Devuelve (lat, lon, nombre_oficial) o None si no la encuentra.
    """
    params = {"name": ciudad, "count": 1, "language": "es", "format": "json"}
    try:
        resp = requests.get(URL_GEO, params=params, timeout=10)
        resp.raise_for_status()
        datos = resp.json()
        if "results" not in datos or not datos["results"]:
            return None
        r = datos["results"][0]
        return r["latitude"], r["longitude"], r["name"], r.get("country", "")
    except requests.RequestException as e:
        print(f"  ❌ Error de conexión al buscar la ciudad: {e}")
        return None


def obtener_clima(lat, lon):
    """
    Consulta el clima actual para unas coordenadas dadas.
    Devuelve un diccionario con temperatura, humedad, viento y descripción.
    """
    params = {
        "latitude"          : lat,
        "longitude"         : lon,
        "current_weather"   : True,
        "hourly"            : "relativehumidity_2m,weathercode",
        "timezone"          : "auto",
        "forecast_days"     : 1
    }
    try:
        resp = requests.get(URL_CLIMA, params=params, timeout=10)
        resp.raise_for_status()
        datos = resp.json()

        actual        = datos["current_weather"]
        temperatura   = actual["temperature"]       # °C
        viento        = actual["windspeed"]          # km/h
        codigo_clima  = actual["weathercode"]
        hora_actual   = actual["time"]

        # Humedad: tomamos el valor de la hora más cercana
        humedad_lista = datos["hourly"]["relativehumidity_2m"]
        humedad       = humedad_lista[0] if humedad_lista else "N/A"

        descripcion   = interpretar_codigo(codigo_clima)

        return {
            "temperatura" : temperatura,
            "viento_kmh"  : viento,
            "humedad_pct" : humedad,
            "descripcion" : descripcion,
            "hora_api"    : hora_actual
        }
    except requests.RequestException as e:
        print(f"  ❌ Error al obtener clima: {e}")
        return None


def interpretar_codigo(codigo):
    """Convierte el código WMO de clima en texto legible en español."""
    tabla = {
        0: "☀️  Despejado",
        1: "🌤  Mayormente despejado",
        2: "⛅  Parcialmente nublado",
        3: "☁️  Nublado",
        45: "🌫  Niebla",
        48: "🌫  Niebla con escarcha",
        51: "🌦  Llovizna leve",
        53: "🌦  Llovizna moderada",
        61: "🌧  Lluvia leve",
        63: "🌧  Lluvia moderada",
        65: "🌧  Lluvia intensa",
        71: "🌨  Nieve leve",
        80: "🌦  Aguaceros leves",
        81: "🌧  Aguaceros moderados",
        95: "⛈  Tormenta eléctrica",
        99: "⛈  Tormenta con granizo",
    }
    return tabla.get(codigo, f"Código {codigo}")


def guardar_en_csv(ciudad, pais, clima):
    """Agrega una fila al historial CSV con los datos del clima consultado."""
    encabezados = ["Fecha", "Hora", "Ciudad", "País",
                   "Temperatura_C", "Humedad_%", "Viento_kmh", "Descripción"]

    existe = os.path.exists(ARCHIVO_HISTORIAL)

    with open(ARCHIVO_HISTORIAL, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=encabezados)
        if not existe:
            writer.writeheader()   # Solo escribe encabezados la primera vez
        writer.writerow({
            "Fecha"         : datetime.now().strftime("%d/%m/%Y"),
            "Hora"          : datetime.now().strftime("%H:%M:%S"),
            "Ciudad"        : ciudad,
            "País"          : pais,
            "Temperatura_C" : clima["temperatura"],
            "Humedad_%"     : clima["humedad_pct"],
            "Viento_kmh"    : clima["viento_kmh"],
            "Descripción"   : clima["descripcion"]
        })


def mostrar_clima(ciudad, pais, clima):
    """Imprime el resultado del clima de forma legible en consola."""
    print("\n" + "=" * 50)
    print(f"  🌍 {ciudad}, {pais}")
    print(f"  📅 {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print("=" * 50)
    print(f"  {clima['descripcion']}")
    print(f"  🌡️  Temperatura : {clima['temperatura']} °C")
    print(f"  💧 Humedad     : {clima['humedad_pct']} %")
    print(f"  💨 Viento      : {clima['viento_kmh']} km/h")
    print("=" * 50)


def ver_historial():
    """Muestra las últimas 10 consultas del historial CSV."""
    if not os.path.exists(ARCHIVO_HISTORIAL):
        print("\n  📭 No hay historial aún. Consulta una ciudad primero.")
        return
    with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))

    print(f"\n  📊 Últimas {min(10, len(filas))} consultas:")
    print("-" * 70)
    for fila in filas[-10:]:
        print(f"  {fila['Fecha']} {fila['Hora']} | {fila['Ciudad']}, {fila['País']} | "
              f"{fila['Temperatura_C']}°C | {fila['Descripción']}")
    print("-" * 70)
    print(f"  💾 Historial completo en: {ARCHIVO_HISTORIAL}")


# ── MENÚ PRINCIPAL ─────────────────────────────────────────

def menu():
    while True:
        print("\n" + "=" * 50)
        print("  🌤️  SCRAPER DE CLIMA | by Daniel Martínez")
        print("=" * 50)
        print("  1) Consultar clima de una ciudad")
        print("  2) Ver historial de consultas")
        print("  0) Salir")
        print("=" * 50)

        opcion = input("  Elige una opción: ").strip()

        if opcion == "1":
            ciudad = input("\n  Nombre de la ciudad: ").strip()
            if not ciudad:
                print("  ⚠️  Ingresa una ciudad válida.")
                continue

            print(f"\n  🔍 Buscando '{ciudad}'...")
            resultado = obtener_coordenadas(ciudad)

            if not resultado:
                print(f"  ❌ No se encontró la ciudad '{ciudad}'. Intenta con otro nombre.")
                continue

            lat, lon, nombre_oficial, pais = resultado
            print(f"  📍 Encontrado: {nombre_oficial}, {pais} ({lat}, {lon})")

            clima = obtener_clima(lat, lon)
            if not clima:
                continue

            mostrar_clima(nombre_oficial, pais, clima)
            guardar_en_csv(nombre_oficial, pais, clima)
            print(f"\n  💾 Guardado en historial: {ARCHIVO_HISTORIAL}")

        elif opcion == "2":
            ver_historial()

        elif opcion == "0":
            print("\n  👋 ¡Hasta luego!\n")
            break
        else:
            print("  ⚠️  Opción inválida.")


# ── EJECUCIÓN ─────────────────────────────────────────────
if __name__ == "__main__":
    menu()
