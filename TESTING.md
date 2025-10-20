# 🧪 Guía de Pruebas - AutoClass Helper

Esta guía te ayudará a probar todas las funcionalidades de AutoClass Helper.

## 🚀 Preparación

### 1. Instalación
```bash
cd autoclass_helper
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configuración Mínima
Crea un archivo `.env`:
```bash
cp .env.example .env
```

## 🔍 Pruebas por Módulo

### Prueba 1: Verificar Instalación

```bash
python -c "import sys; print(f'Python {sys.version}')"
python -c "import colorama, schedule, dotenv; print('✓ Dependencias instaladas')"
```

**Resultado esperado:** Versión de Python 3.10+ y mensaje de éxito

### Prueba 2: Ejecutar sin Configuración

```bash
python main.py
```

**Resultado esperado:**
- Aplicación inicia correctamente
- Muestra advertencia de servicios no configurados
- Menú principal se muestra

**Acciones:**
1. Selecciona opción 8 (Configuración)
2. Verifica que muestre "✗ No configurado" en todos los servicios
3. Selecciona opción 0 para salir

### Prueba 3: Helpers y Utilidades

```bash
python -c "
from utils.helpers import *
print_success('Test de éxito')
print_error('Test de error')
print_warning('Test de advertencia')
print_info('Test de información')
print('✓ Helpers funcionando')
"
```

**Resultado esperado:** Mensajes con colores diferentes

### Prueba 4: Notion API (Sin Configurar)

```bash
python -c "
from modules.notion_api import NotionAPI
notion = NotionAPI()
print(f'Configurado: {notion.is_configured()}')
print('✓ Módulo Notion cargado')
"
```

**Resultado esperado:**
- `Configurado: False`
- Sin errores de importación

### Prueba 5: Google Drive API (Sin Configurar)

```bash
python -c "
from modules.google_drive_api import GoogleDriveAPI
drive = GoogleDriveAPI()
print(f'Configurado: {drive.is_configured()}')
print('✓ Módulo Drive cargado')
"
```

**Resultado esperado:**
- `Configurado: False`
- Sin errores de importación

### Prueba 6: Scheduler

```bash
python -c "
from modules.scheduler import TaskScheduler
scheduler = TaskScheduler()
scheduler.add_reminder('14:00', 'Test reminder')
print(f'Recordatorios: {len(scheduler.list_reminders())}')
print('✓ Scheduler funcionando')
"
```

**Resultado esperado:**
- `Recordatorios: 1`
- Mensaje de éxito al añadir recordatorio

### Prueba 7: Ejemplos de Uso

```bash
python examples.py
```

**Acciones:**
1. Selecciona opción 5 (Funciones Auxiliares)
2. Verifica que muestre ejemplos de formateo
3. Selecciona opción 0 para salir

**Resultado esperado:** Ejemplos se ejecutan sin errores

### Prueba 8: Logging

```bash
python -c "
from utils.helpers import setup_logging
logger = setup_logging('INFO')
logger.info('Test de logging')
print('✓ Sistema de logging configurado')
"
```

**Resultado esperado:**
- Carpeta `logs/` creada
- Archivo de log generado
- Mensaje en consola y archivo

Verificar:
```bash
ls -la logs/
cat logs/autoclass_*.log
```

## 🔧 Pruebas con Configuración

### Prueba 9: Notion API (Configurado)

**Pre-requisito:** Configurar `NOTION_API_KEY` y `NOTION_DATABASE_ID` en `.env`

```bash
python -c "
from modules.notion_api import NotionAPI
notion = NotionAPI()
if notion.is_configured():
    print('✓ Notion configurado')
    if notion.test_connection():
        print('✓ Conexión exitosa')
        tasks = notion.get_all_tasks()
        print(f'✓ Tareas obtenidas: {len(tasks)}')
else:
    print('⚠ Notion no configurado')
"
```

**Resultado esperado:**
- Conexión exitosa
- Número de tareas (puede ser 0)

### Prueba 10: Google Drive API (Configurado)

**Pre-requisito:** Archivo `credentials.json` en la raíz

```bash
python -c "
from modules.google_drive_api import GoogleDriveAPI
drive = GoogleDriveAPI()
if drive.is_configured():
    print('✓ Drive configurado')
    if drive.test_connection():
        print('✓ Conexión exitosa')
        files = drive.list_files(max_results=5)
        print(f'✓ Archivos listados: {len(files)}')
else:
    print('⚠ Drive no configurado')
"
```

**Resultado esperado:**
- Primera vez: Abre navegador para autenticación
- Conexión exitosa
- Lista de archivos

### Prueba 11: Crear Tarea en Notion

```bash
python main.py
```

**Acciones:**
1. Selecciona opción 3 (Añadir nueva tarea)
2. Título: "Tarea de prueba"
3. Descripción: "Esta es una prueba"
4. Prioridad: 2 (Media)
5. Fecha: 2025-12-31

**Resultado esperado:**
- Tarea creada exitosamente
- Aparece en Notion

### Prueba 12: Ver Estadísticas

```bash
python main.py
```

**Acciones:**
1. Selecciona opción 6 (Ver estadísticas)

**Resultado esperado:**
- Muestra estadísticas de Notion (si configurado)
- Muestra estadísticas de Drive (si configurado)
- Muestra recordatorios activos

### Prueba 13: Scheduler en Acción

```bash
python -c "
from modules.scheduler import TaskScheduler
import time

scheduler = TaskScheduler()
scheduler.add_reminder('$(date -v+1M +'%H:%M')', 'Test en 1 minuto')
print('Recordatorio programado para dentro de 1 minuto')
print('Iniciando scheduler...')
scheduler.start(blocking=False)

print('Esperando 65 segundos...')
time.sleep(65)

scheduler.stop()
print('✓ Test completado')
"
```

**Resultado esperado:**
- Recordatorio se ejecuta después de 1 minuto
- Mensaje aparece en consola

### Prueba 14: Sincronización Completa

```bash
python main.py
```

**Acciones:**
1. Selecciona opción 7 (Sincronizar todo)

**Resultado esperado:**
- Sincroniza Notion (si configurado)
- Sincroniza Drive (si configurado)
- Muestra resumen de sincronización

## 📊 Checklist de Funcionalidades

### Funcionalidades Básicas
- [ ] Aplicación inicia sin errores
- [ ] Menú se muestra correctamente
- [ ] Colores funcionan en consola
- [ ] Navegación entre opciones funciona
- [ ] Salir cierra correctamente

### Notion Integration
- [ ] Conexión con Notion exitosa
- [ ] Listar tareas funciona
- [ ] Crear tarea funciona
- [ ] Filtrar por prioridad funciona
- [ ] Estadísticas se generan correctamente

### Google Drive Integration
- [ ] Autenticación OAuth funciona
- [ ] Listar archivos funciona
- [ ] Buscar archivos funciona
- [ ] Filtrar por tipo funciona
- [ ] Archivos recientes se muestran

### Scheduler
- [ ] Añadir recordatorio simple funciona
- [ ] Recordatorio de tarea funciona
- [ ] Horario Pomodoro se crea
- [ ] Scheduler inicia/detiene correctamente
- [ ] Verificación de tareas próximas funciona

### Utilidades
- [ ] Logging funciona
- [ ] Formateo de fechas correcto
- [ ] Formateo de tamaños correcto
- [ ] Colores se muestran correctamente
- [ ] Validación de entrada funciona

## 🐛 Problemas Comunes y Soluciones

### Error: ModuleNotFoundError
**Solución:**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Error: Notion no configurado
**Solución:**
1. Verifica que `.env` exista
2. Verifica que tenga `NOTION_API_KEY` y `NOTION_DATABASE_ID`
3. Verifica que los valores no estén vacíos

### Error: Google Drive authentication failed
**Solución:**
1. Verifica que `credentials.json` esté en la raíz
2. Elimina `token.pickle` y vuelve a autenticar
3. Verifica que la API esté habilitada en Google Cloud

### Error: No se muestran colores
**Solución:**
```bash
pip install --upgrade colorama
```

En Windows, ejecuta al inicio:
```python
from colorama import init
init()
```

## 📈 Métricas de Éxito

Un proyecto exitoso debe:
- ✅ Iniciar sin errores
- ✅ Todas las importaciones funcionan
- ✅ Al menos un servicio (Notion o Drive) configurado
- ✅ Crear y listar tareas funciona
- ✅ Recordatorios se pueden programar
- ✅ Logs se generan correctamente
- ✅ Documentación es clara y completa

## 🎯 Próximos Pasos

Después de probar:
1. Documenta cualquier bug encontrado
2. Añade mejoras basadas en la experiencia
3. Crea issues en GitHub para bugs
4. Comparte con otros para feedback
5. Itera y mejora

---

**¡Proyecto probado y listo para usar!** ✅
