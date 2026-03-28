# 📋 Gestor de Tareas por Consola

Aplicación de consola en Python para gestionar tareas personales con prioridades. Todo se guarda localmente en un archivo JSON — sin internet, sin cuentas, sin apps de terceros.

---

## 🎯 ¿Qué hace?

- ➕ Agregar tareas con nombre y prioridad (Alta / Media / Baja)
- 📋 Ver todas las tareas ordenadas por prioridad
- ✅ Marcar tareas como completadas
- 🗑️ Eliminar tareas individuales
- 🧹 Limpiar todas las completadas de una vez
- 💾 Guarda automáticamente en `tareas.json` (no se pierde nada al cerrar)

---

## 🛠️ Requisitos

- Python 3.x
- Sin dependencias externas

---

## 🚀 Cómo usarlo

**1. Clona el repositorio:**
```bash
git clone https://github.com/Dmnlabs-dev/automatizacion-python-ia.git
cd automatizacion-python-ia/proyecto2-gestor-tareas
```

**2. Ejecuta el script:**
```bash
python gestor_tareas.py
```

**3. Navega por el menú:**
```
══════════════════════════════════════════════════════
  🗂️  GESTOR DE TAREAS | by Daniel Martínez
══════════════════════════════════════════════════════
  1) Ver tareas
  2) Agregar tarea
  3) Marcar como completada
  4) Eliminar tarea
  5) Limpiar completadas
  0) Salir
```

---

## 📂 Archivos generados

```
proyecto2-gestor-tareas/
├── gestor_tareas.py   → Script principal
└── tareas.json        → Se crea automáticamente al agregar la primera tarea
```

### Ejemplo de `tareas.json`:
```json
[
  {
    "id": 1,
    "nombre": "Subir proyectos a GitHub",
    "prioridad": "🔴 Alta",
    "completada": false,
    "fecha": "27/03/2026"
  }
]
```

---

## 👤 Autor

**Daniel Martínez**  
Técnico en Sistemas Teleinformáticos  
[LinkedIn](https://www.linkedin.com/in/daniel-martinez-teleinformatica) · [GitHub](https://github.com/Dmnlabs-dev)
