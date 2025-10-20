# 🚀 Guía de Configuración - AutoClass Helper

Esta guía te ayudará a configurar AutoClass Helper paso a paso.

## 📋 Requisitos Previos

- Python 3.10 o superior instalado
- Cuenta de Notion (opcional pero recomendado)
- Cuenta de Google (opcional pero recomendado)
- Terminal/Línea de comandos

## 🔧 Instalación Paso a Paso

### 1. Clonar o Descargar el Proyecto

```bash
git clone https://github.com/tuusuario/autoclass-helper.git
cd autoclass-helper
```

### 2. Crear Entorno Virtual

**En macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

## 🔑 Configuración de APIs

### Configurar Notion API

#### Paso 1: Crear una Integración en Notion

1. Ve a [https://www.notion.so/my-integrations](https://www.notion.so/my-integrations)
2. Haz clic en **"+ New integration"**
3. Dale un nombre (ej: "AutoClass Helper")
4. Selecciona el workspace donde quieres usarlo
5. Haz clic en **"Submit"**
6. Copia el **"Internal Integration Token"** (empieza con `secret_...`)

#### Paso 2: Crear una Base de Datos en Notion

1. Abre Notion y crea una nueva página
2. Añade una base de datos (tipo tabla)
3. Asegúrate de que tenga estas columnas:
   - **Nombre** (Title)
   - **Estado** (Status) - con opciones: Pendiente, En Progreso, Completada
   - **Prioridad** (Select) - con opciones: Alta, Media, Baja
   - **Fecha** (Date)

#### Paso 3: Compartir la Base de Datos con tu Integración

1. Abre la página de tu base de datos en Notion
2. Haz clic en los tres puntos (...) en la esquina superior derecha
3. Ve a **"Connections"** o **"Add connections"**
4. Busca y selecciona tu integración ("AutoClass Helper")

#### Paso 4: Obtener el ID de la Base de Datos

1. Abre tu base de datos en Notion
2. Copia la URL de la página
3. El ID está entre la última `/` y el `?` (si existe)
   
   Ejemplo de URL:
   ```
   https://www.notion.so/miworkspace/123abc456def789?v=...
   ```
   El ID es: `123abc456def789`

### Configurar Google Drive API

#### Paso 1: Crear un Proyecto en Google Cloud

1. Ve a [Google Cloud Console](https://console.cloud.google.com/)
2. Crea un nuevo proyecto o selecciona uno existente
3. Dale un nombre (ej: "AutoClass Helper")

#### Paso 2: Habilitar la API de Google Drive

1. En el menú lateral, ve a **"APIs & Services" > "Library"**
2. Busca **"Google Drive API"**
3. Haz clic en ella y luego en **"Enable"**

#### Paso 3: Crear Credenciales OAuth 2.0

1. Ve a **"APIs & Services" > "Credentials"**
2. Haz clic en **"+ CREATE CREDENTIALS"**
3. Selecciona **"OAuth client ID"**
4. Si es tu primera vez, configura la pantalla de consentimiento:
   - Tipo: Externo
   - Nombre de la app: AutoClass Helper
   - Email de soporte: tu email
   - Scopes: No añadas ninguno por ahora
5. Tipo de aplicación: **"Desktop app"**
6. Dale un nombre (ej: "AutoClass Desktop")
7. Haz clic en **"Create"**

#### Paso 4: Descargar Credenciales

1. Descarga el archivo JSON de credenciales
2. Renómbralo a `credentials.json`
3. Colócalo en la raíz del proyecto (junto a `main.py`)

#### Paso 5: Obtener ID de Carpeta (Opcional)

1. Abre Google Drive en tu navegador
2. Crea o abre la carpeta que quieres usar
3. Copia la URL
4. El ID está después de `/folders/`
   
   Ejemplo:
   ```
   https://drive.google.com/drive/folders/1a2b3c4d5e6f7g8h9i0j
   ```
   El ID es: `1a2b3c4d5e6f7g8h9i0j`

## 📝 Configurar Variables de Entorno

1. Copia el archivo de ejemplo:
   ```bash
   cp .env.example .env
   ```

2. Edita el archivo `.env` con tus credenciales:
   ```env
   # Notion API Configuration
   NOTION_API_KEY=secret_tu_token_aqui
   NOTION_DATABASE_ID=tu_database_id_aqui
   
   # Google Drive API Configuration
   GOOGLE_DRIVE_FOLDER_ID=tu_folder_id_aqui
   
   # Scheduler Configuration
   REMINDER_TIME=09:00
   TIMEZONE=Europe/Madrid
   
   # Logging Configuration
   LOG_LEVEL=INFO
   ```

## ▶️ Primera Ejecución

### 1. Ejecutar la Aplicación

```bash
python main.py
```

### 2. Autenticación con Google Drive (Primera vez)

Si configuraste Google Drive:
1. Se abrirá automáticamente tu navegador
2. Inicia sesión con tu cuenta de Google
3. Autoriza la aplicación
4. Cierra el navegador y vuelve a la terminal

Se creará un archivo `token.pickle` que guardará tu sesión.

### 3. Verificar Conexiones

En el menú principal:
1. Selecciona opción **8** (Configuración)
2. Verifica que los servicios estén activos
3. Selecciona opción **7** (Sincronizar todo) para probar las conexiones

## 🎯 Uso Básico

### Ver Tareas de Notion
- Opción **1** en el menú principal
- Muestra todas tus tareas pendientes

### Ver Archivos de Drive
- Opción **2** en el menú principal
- Lista tus archivos más recientes

### Añadir Nueva Tarea
- Opción **3** en el menú principal
- Sigue las instrucciones en pantalla

### Configurar Recordatorios
- Opción **5** en el menú principal
- Puedes crear recordatorios simples o horarios de estudio

## 🐛 Solución de Problemas

### Error: "Notion no está configurado"
- Verifica que `NOTION_API_KEY` y `NOTION_DATABASE_ID` estén en `.env`
- Asegúrate de haber compartido la base de datos con tu integración

### Error: "Google Drive no está configurado"
- Verifica que `credentials.json` esté en la raíz del proyecto
- Asegúrate de haber habilitado la API de Google Drive

### Error: "ModuleNotFoundError"
- Asegúrate de haber activado el entorno virtual
- Ejecuta: `pip install -r requirements.txt`

### Los recordatorios no funcionan
- Inicia el scheduler desde la opción **5** > **4**
- El scheduler debe estar activo para que funcionen los recordatorios

## 📚 Recursos Adicionales

- [Documentación de Notion API](https://developers.notion.com/)
- [Documentación de Google Drive API](https://developers.google.com/drive)
- [Python Schedule](https://schedule.readthedocs.io/)

## 💡 Consejos

1. **Seguridad**: Nunca compartas tu archivo `.env` ni subas `credentials.json` a GitHub
2. **Backup**: Haz copias de seguridad de tu archivo `.env`
3. **Testing**: Prueba primero con una base de datos de prueba en Notion
4. **Logs**: Revisa los logs en la carpeta `logs/` si algo no funciona

## 🤝 Soporte

Si tienes problemas:
1. Revisa los logs en `logs/autoclass_YYYYMMDD.log`
2. Verifica la configuración con la opción **8** del menú
3. Consulta la sección de Issues en GitHub

---

**¡Listo!** Ya puedes usar AutoClass Helper para organizar tu vida académica. 🎓
