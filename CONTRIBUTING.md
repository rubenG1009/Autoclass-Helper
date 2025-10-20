# 🤝 Guía de Contribución

¡Gracias por tu interés en contribuir a AutoClass Helper! Este documento te guiará en el proceso.

## 📋 Código de Conducta

- Sé respetuoso y constructivo
- Acepta críticas constructivas
- Enfócate en lo que es mejor para la comunidad
- Muestra empatía hacia otros miembros

## 🐛 Reportar Bugs

Antes de reportar un bug:
1. Verifica que no esté ya reportado en Issues
2. Asegúrate de usar la última versión
3. Verifica tu configuración (`.env`, credenciales, etc.)

### Template para reportar bugs:

```markdown
**Descripción del bug**
Descripción clara y concisa del problema.

**Pasos para reproducir**
1. Ve a '...'
2. Haz clic en '...'
3. Observa el error

**Comportamiento esperado**
Qué esperabas que sucediera.

**Screenshots**
Si aplica, añade capturas de pantalla.

**Entorno:**
 - OS: [e.g. macOS, Windows, Linux]
 - Python: [e.g. 3.10]
 - Versión: [e.g. 1.0]

**Logs**
Incluye logs relevantes de `logs/autoclass_*.log`
```

## 💡 Sugerir Mejoras

Las sugerencias son bienvenidas. Abre un Issue con:
- Descripción clara de la mejora
- Por qué sería útil
- Ejemplos de uso si es posible

## 🔧 Pull Requests

### Proceso

1. **Fork el repositorio**
2. **Crea una rama** desde `main`:
   ```bash
   git checkout -b feature/nueva-funcionalidad
   ```
3. **Haz tus cambios** siguiendo las guías de estilo
4. **Añade tests** si es aplicable
5. **Actualiza la documentación** si es necesario
6. **Commit** con mensajes descriptivos:
   ```bash
   git commit -m "feat: añadir función para exportar tareas"
   ```
7. **Push** a tu fork:
   ```bash
   git push origin feature/nueva-funcionalidad
   ```
8. **Abre un Pull Request** con descripción detallada

### Guías de Estilo

#### Python

- Sigue PEP 8
- Usa type hints cuando sea posible
- Documenta funciones con docstrings
- Nombres descriptivos para variables y funciones
- Máximo 100 caracteres por línea

Ejemplo:
```python
def calcular_dias_restantes(fecha_objetivo: str) -> Optional[int]:
    """
    Calcula los días restantes hasta una fecha objetivo.
    
    Args:
        fecha_objetivo: Fecha en formato ISO (YYYY-MM-DD)
    
    Returns:
        Número de días o None si la fecha es inválida
    """
    # Implementación...
```

#### Commits

Usa [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` Nueva funcionalidad
- `fix:` Corrección de bug
- `docs:` Cambios en documentación
- `style:` Formato, punto y coma, etc.
- `refactor:` Refactorización de código
- `test:` Añadir o modificar tests
- `chore:` Mantenimiento, dependencias, etc.

Ejemplos:
```
feat: añadir integración con Google Calendar
fix: corregir error al parsear fechas en Notion
docs: actualizar README con nuevas instrucciones
```

### Checklist antes de PR

- [ ] El código sigue las guías de estilo
- [ ] He añadido docstrings a funciones nuevas
- [ ] He actualizado la documentación si es necesario
- [ ] He probado los cambios localmente
- [ ] No hay errores de linting
- [ ] Los commits tienen mensajes descriptivos

## 🧪 Testing

Aunque actualmente no hay tests automatizados, al contribuir:
1. Prueba tu código manualmente
2. Verifica que no rompa funcionalidad existente
3. Documenta cómo probaste los cambios

## 📁 Estructura del Proyecto

```
autoclass_helper/
├── main.py              # Punto de entrada
├── modules/             # Módulos principales
│   ├── notion_api.py
│   ├── google_drive_api.py
│   └── scheduler.py
├── utils/               # Utilidades
│   └── helpers.py
├── data/                # Datos locales
├── logs/                # Logs de la aplicación
└── docs/                # Documentación adicional
```

## 🎯 Áreas de Contribución

### Funcionalidades deseadas

- [ ] Tests unitarios
- [ ] Integración con Google Calendar
- [ ] Exportar tareas a CSV/PDF
- [ ] Notificaciones de escritorio
- [ ] Interfaz web (Flask/FastAPI)
- [ ] Soporte para múltiples bases de datos de Notion
- [ ] Sincronización bidireccional
- [ ] Temas personalizables en consola

### Mejoras de código

- [ ] Añadir type hints completos
- [ ] Mejorar manejo de errores
- [ ] Optimizar queries a APIs
- [ ] Añadir caché para reducir llamadas
- [ ] Implementar retry logic

### Documentación

- [ ] Tutoriales en video
- [ ] Más ejemplos de uso
- [ ] FAQ
- [ ] Traducción a otros idiomas

## 💬 Preguntas

Si tienes preguntas:
1. Revisa la documentación existente
2. Busca en Issues cerrados
3. Abre un nuevo Issue con la etiqueta `question`

## 🙏 Reconocimientos

Todos los contribuidores serán añadidos al README.

---

**¡Gracias por contribuir a AutoClass Helper!** 🎓
