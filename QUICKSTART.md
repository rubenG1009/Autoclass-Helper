# ⚡ Inicio Rápido - AutoClass Helper

Guía rápida para empezar a usar AutoClass Helper en menos de 5 minutos.

## 🚀 Instalación Rápida

```bash
# 1. Navega al directorio del proyecto
cd autoclass_helper

# 2. Crea y activa el entorno virtual
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# 3. Instala las dependencias
pip install -r requirements.txt

# 4. Copia el archivo de configuración
cp .env.example .env
```

## ⚙️ Configuración Mínima

Edita el archivo `.env` con tus credenciales:

```env
# Solo Notion (mínimo recomendado)
NOTION_API_KEY=secret_tu_token_aqui
NOTION_DATABASE_ID=tu_database_id_aqui
```

### Obtener Token de Notion (2 minutos)

1. Ve a https://www.notion.so/my-integrations
2. Clic en **"+ New integration"**
3. Copia el token que empieza con `secret_`
4. En Notion, crea una base de datos con columnas: Nombre, Estado, Prioridad, Fecha
5. Comparte la base de datos con tu integración
6. Copia el ID de la URL de tu base de datos

## ▶️ Ejecutar

```bash
python main.py
```

## 🎯 Primeros Pasos

1. **Ver tareas** → Opción 1
2. **Añadir tarea** → Opción 3
3. **Ver estadísticas** → Opción 6

## 📚 Más Información

- **Configuración completa**: Ver `SETUP.md`
- **Documentación**: Ver `README.md`
- **Ejemplos de código**: Ejecutar `python examples.py`

## 🆘 Problemas Comunes

**Error: "Notion no está configurado"**
→ Verifica que el `.env` tenga `NOTION_API_KEY` y `NOTION_DATABASE_ID`

**Error: "ModuleNotFoundError"**
→ Activa el entorno virtual: `source venv/bin/activate`

**No veo mis tareas**
→ Asegúrate de haber compartido la base de datos con tu integración en Notion

---

**¡Listo para empezar!** 🎓
