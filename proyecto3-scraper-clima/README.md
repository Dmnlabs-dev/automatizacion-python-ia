# 🌤️ Scraper de Clima con Historial CSV

Script en Python que consulta el clima actual de cualquier ciudad del mundo usando la API gratuita de **Open-Meteo** (sin registro ni API key) y guarda un historial automático en CSV.

---

## 🎯 ¿Qué hace?

- 🔍 Busca cualquier ciudad por nombre
- 🌡️ Consulta temperatura, humedad, viento y descripción del clima
- 💾 Guarda cada consulta automáticamente en `historial_clima.csv`
- 📊 Muestra las últimas 10 consultas del historial en consola
- ✅ Sin API key, sin registro, 100% gratuito

---

## 🛠️ Requisitos

- Python 3.x
- Librería `requests`:

```bash
pip install requests
```

---

## 🚀 Cómo usarlo

**1. Clona el repositorio:**
```bash
git clone https://github.com/Dmnlabs-dev/automatizacion-python-ia.git
cd automatizacion-python-ia/proyecto3-scraper-clima
```

**2. Instala la dependencia:**
```bash
pip install requests
```

**3. Ejecuta:**
```bash
python scraper_clima.py
```

**4. Elige una opción del menú:**
```
══════════════════════════════════════════════════
  🌤️  SCRAPER DE CLIMA | by Daniel Martínez
══════════════════════════════════════════════════
  1) Consultar clima de una ciudad
  2) Ver historial de consultas
  0) Salir
```

---

## 📋 Ejemplo de salida

```
  🔍 Buscando 'Manizales'...
  📍 Encontrado: Manizales, Colombia (5.07, -75.52)

══════════════════════════════════════════════════
  🌍 Manizales, Colombia
  📅 27/03/2026 18:45
══════════════════════════════════════════════════
  🌦  Llovizna leve
  🌡️  Temperatura : 17.3 °C
  💧 Humedad     : 82 %
  💨 Viento      : 9.2 km/h
══════════════════════════════════════════════════
```

---

## 📂 Archivos generados

```
proyecto3-scraper-clima/
├── scraper_clima.py        → Script principal
└── historial_clima.csv     → Se crea automáticamente
```

### Ejemplo de `historial_clima.csv`:
```
Fecha,Hora,Ciudad,País,Temperatura_C,Humedad_%,Viento_kmh,Descripción
27/03/2026,18:45:00,Manizales,Colombia,17.3,82,9.2,🌦 Llovizna leve
27/03/2026,18:47:00,Bogotá,Colombia,14.1,78,12.0,☁️ Nublado
```

---

## 🔗 APIs utilizadas

- **Open-Meteo Geocoding** — Convierte nombre de ciudad en coordenadas
- **Open-Meteo Forecast** — Clima actual y pronóstico
- Ambas son gratuitas y no requieren registro

---

## 👤 Autor

**Daniel Martínez**  
Técnico en Sistemas Teleinformáticos  
[LinkedIn](https://www.linkedin.com/in/daniel-martinez-teleinformatica) · [GitHub](https://github.com/Dmnlabs-dev)
