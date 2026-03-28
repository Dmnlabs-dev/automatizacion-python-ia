# 📁 Organizador Automático de Carpetas

Script de Python que clasifica automáticamente los archivos de cualquier carpeta en subcarpetas organizadas por tipo, con registro de actividad en log.

---

## 🎯 ¿Qué hace?

- Escanea una carpeta (por defecto: **Descargas**)
- Detecta la extensión de cada archivo
- Lo mueve a la subcarpeta correspondiente:

| Carpeta | Tipos de archivo |
|---|---|
| 📷 Imágenes | .jpg .png .gif .svg .webp |
| 🎬 Videos | .mp4 .avi .mkv .mov |
| 🎵 Audio | .mp3 .wav .flac .aac |
| 📄 Documentos | .pdf .docx .xlsx .pptx .txt |
| 💻 Código | .py .js .html .css .json |
| 🗜️ Comprimidos | .zip .rar .7z .tar |
| ⚙️ Ejecutables | .exe .msi |
| 📦 Otros | Todo lo que no encaje |

- Guarda un **log** `.txt` con cada archivo movido y su timestamp
- Evita sobreescribir archivos con el mismo nombre

---

## 🛠️ Requisitos

- Python 3.x
- No requiere librerías externas (solo módulos de la librería estándar)

---

## 🚀 Cómo usarlo

**1. Clona el repositorio:**
```bash
git clone https://github.com/Dmnlabs-dev/automatizacion-python-ia.git
cd automatizacion-python-ia/proyecto1-organizador
```

**2. (Opcional) Cambia la carpeta objetivo** en la línea 18 de `organizar_carpeta.py`:
```python
CARPETA_OBJETIVO = r"C:\Users\TuUsuario\Downloads"
```

**3. Ejecuta el script:**
```bash
python organizar_carpeta.py
```

**4. Confirma cuando te pregunte y listo ✅**

---

## 📂 Estructura después de ejecutar

```
Downloads/
├── Imágenes/
│   └── foto_vacaciones.jpg
├── Documentos/
│   └── contrato.pdf
├── Videos/
│   └── tutorial.mp4
├── Código/
│   └── script.py
└── organizer_log.txt
```

---

## 👤 Autor

**Daniel Martínez**  
Técnico en Sistemas Teleinformáticos  
[LinkedIn](https://www.linkedin.com/in/daniel-martinez-teleinformatica) · [GitHub](https://github.com/Dmnlabs-dev)
