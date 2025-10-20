"""
Ejemplos de uso de AutoClass Helper

Este archivo contiene ejemplos de cómo usar cada módulo de forma programática.
Útil para entender el funcionamiento interno y crear scripts personalizados.
"""

from dotenv import load_dotenv
from modules.notion_api import NotionAPI
from modules.google_drive_api import GoogleDriveAPI
from modules.scheduler import TaskScheduler
from utils.helpers import print_success, print_info, print_header

# Cargar variables de entorno
load_dotenv()


def ejemplo_notion():
    """Ejemplo de uso del módulo de Notion."""
    print_header("EJEMPLO: Notion API")
    
    # Inicializar cliente
    notion = NotionAPI()
    
    if not notion.is_configured():
        print("⚠️  Notion no está configurado")
        return
    
    # Probar conexión
    print_info("Probando conexión...")
    notion.test_connection()
    
    # Obtener todas las tareas
    print_info("\nObteniendo tareas...")
    tasks = notion.get_all_tasks()
    print_success(f"Se obtuvieron {len(tasks)} tareas")
    
    # Mostrar primeras 3 tareas
    for i, task in enumerate(tasks[:3], 1):
        print(f"\n{i}. {task['title']}")
        print(f"   Estado: {task['status']}")
        print(f"   Prioridad: {task['priority']}")
    
    # Obtener solo tareas pendientes
    print_info("\nObteniendo tareas pendientes...")
    pending = notion.get_pending_tasks()
    print_success(f"Tareas pendientes: {len(pending)}")
    
    # Filtrar por prioridad alta
    print_info("\nFiltrando por prioridad alta...")
    high_priority = notion.get_tasks_by_priority("Alta")
    print_success(f"Tareas de alta prioridad: {len(high_priority)}")
    
    # Obtener estadísticas
    print_info("\nObteniendo estadísticas...")
    stats = notion.get_statistics()
    print(f"\nEstadísticas:")
    print(f"  Total: {stats['total']}")
    print(f"  Pendientes: {stats['pending']}")
    print(f"  Completadas: {stats['completed']}")
    print(f"  Vencidas: {stats['overdue']}")
    
    # Crear una tarea de ejemplo (comentado para no crear tareas de prueba)
    # print_info("\nCreando tarea de ejemplo...")
    # notion.create_task(
    #     title="Tarea de prueba",
    #     description="Esta es una tarea creada desde el script de ejemplos",
    #     priority="Media",
    #     due_date="2025-12-31"
    # )


def ejemplo_google_drive():
    """Ejemplo de uso del módulo de Google Drive."""
    print_header("EJEMPLO: Google Drive API")
    
    # Inicializar cliente
    drive = GoogleDriveAPI()
    
    if not drive.is_configured():
        print("⚠️  Google Drive no está configurado")
        return
    
    # Probar conexión
    print_info("Probando conexión...")
    drive.test_connection()
    
    # Listar archivos
    print_info("\nListando archivos recientes...")
    files = drive.list_files(max_results=5)
    print_success(f"Se encontraron {len(files)} archivos")
    
    for i, file in enumerate(files, 1):
        print(f"\n{i}. {file['name']}")
        print(f"   Tipo: {file['type']}")
        print(f"   Tamaño: {file['size_formatted']}")
    
    # Buscar archivos
    print_info("\nBuscando archivos con 'proyecto'...")
    results = drive.search_files("proyecto", max_results=3)
    print_success(f"Se encontraron {len(results)} resultados")
    
    # Obtener archivos por tipo
    print_info("\nObteniendo PDFs...")
    pdfs = drive.get_files_by_type("pdf")
    print_success(f"Se encontraron {len(pdfs)} archivos PDF")
    
    # Obtener archivos recientes (última semana)
    print_info("\nObteniendo archivos de la última semana...")
    recent = drive.get_recent_files(days=7)
    print_success(f"Archivos modificados recientemente: {len(recent)}")


def ejemplo_scheduler():
    """Ejemplo de uso del módulo de Scheduler."""
    print_header("EJEMPLO: Scheduler")
    
    # Inicializar scheduler
    scheduler = TaskScheduler()
    
    # Añadir recordatorio simple
    print_info("Añadiendo recordatorio para las 10:00...")
    scheduler.add_reminder("10:00", "Revisar tareas del día")
    
    # Añadir recordatorio de tarea
    print_info("Añadiendo recordatorio de tarea...")
    scheduler.add_task_reminder(
        task_name="Entregar proyecto final",
        due_date="2025-12-15",
        days_before=3
    )
    
    # Crear horario de estudio
    print_info("\nCreando horario de estudio Pomodoro...")
    scheduler.create_study_schedule(
        start_time="09:00",
        study_duration=50,
        break_duration=10,
        sessions=4
    )
    
    # Listar recordatorios
    print_info("\nRecordatorios activos:")
    reminders = scheduler.list_reminders()
    for i, rem in enumerate(reminders, 1):
        print(f"{i}. {rem.get('time', 'N/A')} - {rem.get('message', 'N/A')}")
    
    # Verificar tareas próximas (ejemplo con datos ficticios)
    print_info("\nVerificando tareas próximas a vencer...")
    ejemplo_tareas = [
        {'title': 'Tarea 1', 'due_date': '2025-10-21', 'status': 'Pendiente'},
        {'title': 'Tarea 2', 'due_date': '2025-10-25', 'status': 'Pendiente'},
        {'title': 'Tarea 3', 'due_date': '2025-11-01', 'status': 'Pendiente'},
    ]
    
    upcoming = scheduler.check_upcoming_tasks(ejemplo_tareas, days_threshold=7)
    print_success(f"Tareas próximas a vencer: {len(upcoming)}")
    
    # Nota: Para iniciar el scheduler en modo no bloqueante:
    # scheduler.start(blocking=False)
    # Para detenerlo:
    # scheduler.stop()


def ejemplo_integracion():
    """Ejemplo de integración de múltiples módulos."""
    print_header("EJEMPLO: Integración de Módulos")
    
    # Inicializar todos los módulos
    notion = NotionAPI()
    drive = GoogleDriveAPI()
    scheduler = TaskScheduler()
    
    # Sincronización completa
    print_info("Realizando sincronización completa...\n")
    
    # 1. Obtener tareas de Notion
    if notion.is_configured():
        print_info("1. Sincronizando con Notion...")
        tasks = notion.get_pending_tasks()
        print_success(f"   ✓ {len(tasks)} tareas sincronizadas")
        
        # Verificar tareas próximas
        upcoming = scheduler.check_upcoming_tasks(tasks, days_threshold=3)
        if upcoming:
            print_info(f"   ⚠️  {len(upcoming)} tarea(s) vencen pronto")
            for task in upcoming:
                print(f"      • {task['title']} - {task['days_left']} día(s)")
    
    # 2. Obtener archivos de Drive
    if drive.is_configured():
        print_info("\n2. Sincronizando con Google Drive...")
        files = drive.get_recent_files(days=7)
        print_success(f"   ✓ {len(files)} archivos recientes")
    
    # 3. Configurar recordatorios automáticos
    print_info("\n3. Configurando recordatorios...")
    scheduler.add_reminder("09:00", "Buenos días! Revisa tus tareas")
    scheduler.add_reminder("18:00", "Fin del día - Revisa tu progreso")
    print_success("   ✓ Recordatorios configurados")
    
    print_info("\n✅ Sincronización completada")


def ejemplo_uso_helpers():
    """Ejemplo de uso de funciones auxiliares."""
    print_header("EJEMPLO: Funciones Auxiliares")
    
    from utils.helpers import (
        format_date, get_days_until, get_priority_color,
        get_status_icon, truncate_text, format_file_size
    )
    
    # Formatear fecha
    print_info("Formateo de fechas:")
    fecha = "2025-10-20"
    print(f"  ISO: {fecha}")
    print(f"  Formateada: {format_date(fecha)}")
    
    # Calcular días hasta una fecha
    print_info("\nDías hasta una fecha:")
    dias = get_days_until("2025-12-31")
    print(f"  Días hasta fin de año: {dias}")
    
    # Colores de prioridad
    print_info("\nColores de prioridad:")
    for prioridad in ['Alta', 'Media', 'Baja']:
        color = get_priority_color(prioridad)
        print(f"  {color}{prioridad}{print_info.__code__.co_consts[0]}")
    
    # Iconos de estado
    print_info("\nIconos de estado:")
    estados = ['Pendiente', 'En Progreso', 'Completada']
    for estado in estados:
        icono = get_status_icon(estado)
        print(f"  {icono} {estado}")
    
    # Truncar texto
    print_info("\nTruncado de texto:")
    texto_largo = "Este es un texto muy largo que necesita ser truncado"
    print(f"  Original: {texto_largo}")
    print(f"  Truncado: {truncate_text(texto_largo, 30)}")
    
    # Formatear tamaño de archivo
    print_info("\nFormateo de tamaño:")
    print(f"  1024 bytes = {format_file_size(1024)}")
    print(f"  1048576 bytes = {format_file_size(1048576)}")
    print(f"  1073741824 bytes = {format_file_size(1073741824)}")


def menu_ejemplos():
    """Menú interactivo de ejemplos."""
    while True:
        print("\n" + "="*50)
        print("EJEMPLOS DE USO - AUTOCLASS HELPER")
        print("="*50)
        print("\n1. Ejemplo de Notion API")
        print("2. Ejemplo de Google Drive API")
        print("3. Ejemplo de Scheduler")
        print("4. Ejemplo de Integración")
        print("5. Ejemplo de Funciones Auxiliares")
        print("6. Ejecutar todos los ejemplos")
        print("0. Salir")
        
        try:
            opcion = input("\nElige una opción: ").strip()
            
            if opcion == "1":
                ejemplo_notion()
            elif opcion == "2":
                ejemplo_google_drive()
            elif opcion == "3":
                ejemplo_scheduler()
            elif opcion == "4":
                ejemplo_integracion()
            elif opcion == "5":
                ejemplo_uso_helpers()
            elif opcion == "6":
                ejemplo_notion()
                ejemplo_google_drive()
                ejemplo_scheduler()
                ejemplo_integracion()
                ejemplo_uso_helpers()
            elif opcion == "0":
                print("\n¡Hasta luego!")
                break
            else:
                print("⚠️  Opción no válida")
            
            input("\nPresiona Enter para continuar...")
        
        except KeyboardInterrupt:
            print("\n\n¡Hasta luego!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            input("\nPresiona Enter para continuar...")


if __name__ == "__main__":
    menu_ejemplos()
