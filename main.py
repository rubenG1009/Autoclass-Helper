"""
AutoClass Helper - Herramienta de automatización para estudiantes

Autor: Rubén García
Versión: 1.0
Descripción: Gestiona tareas, archivos y recordatorios integrándose con Notion y Google Drive
"""

import os
import sys
from datetime import datetime
from dotenv import load_dotenv
from colorama import Fore, Style

# Importar módulos propios
from modules.notion_api import NotionAPI
from modules.google_drive_api import GoogleDriveAPI
from modules.scheduler import TaskScheduler
from utils.helpers import (
    setup_logging, print_header, print_success, print_error, 
    print_warning, print_info, clear_screen, pause, get_user_input,
    create_data_directory, format_date, get_priority_color,
    get_status_icon, truncate_text, validate_env_variables
)


class AutoClassHelper:
    """
    Clase principal de la aplicación AutoClass Helper.
    
    Gestiona la interfaz de usuario y coordina los diferentes módulos.
    """
    
    def __init__(self):
        """Inicializa la aplicación."""
        # Cargar variables de entorno
        load_dotenv()
        
        # Configurar logging
        log_level = os.getenv('LOG_LEVEL', 'INFO')
        self.logger = setup_logging(log_level)
        
        # Crear directorio de datos
        create_data_directory()
        
        # Inicializar módulos
        self.notion = NotionAPI()
        self.drive = GoogleDriveAPI()
        self.scheduler = TaskScheduler()
        
        # Estado de la aplicación
        self.running = True
        
        self.logger.info("AutoClass Helper iniciado")
    
    def show_banner(self):
        """Muestra el banner de bienvenida."""
        clear_screen()
        print(f"{Fore.CYAN}")
        print("╔════════════════════════════════════════════════════════╗")
        print("║                                                        ║")
        print("║           🎓  AUTOCLASS HELPER v1.0  🎓               ║")
        print("║                                                        ║")
        print("║        Automatización para estudiantes                 ║")
        print("║                                                        ║")
        print("╚════════════════════════════════════════════════════════╝")
        print(f"{Style.RESET_ALL}\n")
        print(f"{Fore.YELLOW}Autor: Rubén García{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'─' * 56}{Style.RESET_ALL}\n")
    
    def show_menu(self):
        """Muestra el menú principal."""
        print(f"\n{Fore.GREEN}╔════════════════════ MENÚ PRINCIPAL ═══════════════════╗{Style.RESET_ALL}")
        print(f"{Fore.WHITE}")
        print("  1. 📝 Ver tareas de Notion")
        print("  2. 📁 Ver archivos de Google Drive")
        print("  3. ➕ Añadir nueva tarea")
        print("  4. 🔍 Buscar archivos en Drive")
        print("  5. ⏰ Configurar recordatorios")
        print("  6. 📊 Ver estadísticas")
        print("  7. 🔄 Sincronizar todo")
        print("  8. ⚙️  Configuración")
        print("  9. ℹ️  Ayuda")
        print("  0. ❌ Salir")
        print(f"{Style.RESET_ALL}")
        print(f"{Fore.GREEN}╚═══════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
    
    def view_notion_tasks(self):
        """Muestra las tareas de Notion."""
        clear_screen()
        print_header("📝 TAREAS DE NOTION")
        
        if not self.notion.is_configured():
            print_error("Notion no está configurado")
            print_info("Configura NOTION_API_KEY y NOTION_DATABASE_ID en el archivo .env")
            pause()
            return
        
        # Obtener tareas
        print_info("Obteniendo tareas...")
        tasks = self.notion.get_pending_tasks()
        
        if not tasks:
            print_warning("No hay tareas pendientes")
            pause()
            return
        
        # Mostrar tareas
        print(f"\n{Fore.CYAN}Total de tareas pendientes: {len(tasks)}{Style.RESET_ALL}\n")
        
        for i, task in enumerate(tasks, 1):
            status_icon = get_status_icon(task.get('status', ''))
            priority_color = get_priority_color(task.get('priority', 'media'))
            
            print(f"{i}. {status_icon} {Fore.WHITE}{task['title']}{Style.RESET_ALL}")
            print(f"   Estado: {task.get('status', 'N/A')}")
            print(f"   Prioridad: {priority_color}{task.get('priority', 'N/A')}{Style.RESET_ALL}")
            print(f"   Vencimiento: {format_date(task.get('due_date'))}")
            print()
        
        # Verificar tareas próximas
        upcoming = self.scheduler.check_upcoming_tasks(tasks, days_threshold=3)
        if upcoming:
            print_warning(f"\n⚠️  {len(upcoming)} tarea(s) vencen pronto:")
            for task in upcoming:
                days = task['days_left']
                urgency = "¡HOY!" if days == 0 else f"en {days} día(s)"
                print(f"  • {task['title']} - {urgency}")
        
        pause()
    
    def view_drive_files(self):
        """Muestra archivos de Google Drive."""
        clear_screen()
        print_header("📁 ARCHIVOS DE GOOGLE DRIVE")
        
        if not self.drive.is_configured():
            print_error("Google Drive no está configurado")
            print_info("Sigue las instrucciones del README para configurar Google Drive API")
            pause()
            return
        
        # Obtener archivos
        print_info("Obteniendo archivos...")
        files = self.drive.list_files(max_results=20)
        
        if not files:
            print_warning("No se encontraron archivos")
            pause()
            return
        
        # Mostrar archivos
        print(f"\n{Fore.CYAN}Archivos recientes ({len(files)}):{Style.RESET_ALL}\n")
        
        for i, file in enumerate(files, 1):
            print(f"{i}. 📄 {Fore.WHITE}{truncate_text(file['name'], 40)}{Style.RESET_ALL}")
            print(f"   Tipo: {file['type']} | Tamaño: {file['size_formatted']}")
            print(f"   Modificado: {format_date(file['modified'][:10])}")
            print()
        
        pause()
    
    def add_task(self):
        """Añade una nueva tarea a Notion."""
        clear_screen()
        print_header("➕ AÑADIR NUEVA TAREA")
        
        if not self.notion.is_configured():
            print_error("Notion no está configurado")
            pause()
            return
        
        # Solicitar información de la tarea
        print(f"{Fore.CYAN}Ingresa los datos de la nueva tarea:{Style.RESET_ALL}\n")
        
        title = get_user_input("Título: ", str)
        if not title:
            print_warning("Operación cancelada")
            pause()
            return
        
        description = get_user_input("Descripción (opcional): ", str, "")
        
        # Prioridad
        print("\nPrioridad:")
        print("  1. Alta")
        print("  2. Media")
        print("  3. Baja")
        priority_choice = get_user_input("Elige (1-3): ", int, 2)
        priority_map = {1: "Alta", 2: "Media", 3: "Baja"}
        priority = priority_map.get(priority_choice, "Media")
        
        # Fecha de vencimiento
        due_date = get_user_input("Fecha de vencimiento (YYYY-MM-DD, opcional): ", str, "")
        
        # Validar fecha si se proporcionó
        if due_date:
            try:
                datetime.fromisoformat(due_date)
            except ValueError:
                print_error("Formato de fecha inválido")
                pause()
                return
        
        # Crear tarea
        print_info("\nCreando tarea...")
        success = self.notion.create_task(
            title=title,
            description=description,
            due_date=due_date if due_date else None,
            priority=priority
        )
        
        if success and due_date:
            # Preguntar si quiere añadir recordatorio
            add_reminder = get_user_input("\n¿Añadir recordatorio? (s/n): ", bool, False)
            if add_reminder:
                days_before = get_user_input("¿Cuántos días antes? ", int, 1)
                self.scheduler.add_task_reminder(title, due_date, days_before)
        
        pause()
    
    def search_drive_files(self):
        """Busca archivos en Google Drive."""
        clear_screen()
        print_header("🔍 BUSCAR ARCHIVOS")
        
        if not self.drive.is_configured():
            print_error("Google Drive no está configurado")
            pause()
            return
        
        query = get_user_input("Término de búsqueda: ", str)
        if not query:
            print_warning("Búsqueda cancelada")
            pause()
            return
        
        print_info(f"Buscando '{query}'...")
        files = self.drive.search_files(query)
        
        if not files:
            print_warning("No se encontraron archivos")
            pause()
            return
        
        print(f"\n{Fore.CYAN}Resultados ({len(files)}):{Style.RESET_ALL}\n")
        
        for i, file in enumerate(files, 1):
            print(f"{i}. 📄 {Fore.WHITE}{file['name']}{Style.RESET_ALL}")
            print(f"   Tipo: {file['type']} | Tamaño: {file['size_formatted']}")
            print(f"   URL: {file['url']}")
            print()
        
        pause()
    
    def configure_reminders(self):
        """Configura recordatorios."""
        clear_screen()
        print_header("⏰ CONFIGURAR RECORDATORIOS")
        
        print(f"{Fore.CYAN}Opciones de recordatorios:{Style.RESET_ALL}\n")
        print("  1. Añadir recordatorio simple")
        print("  2. Ver recordatorios activos")
        print("  3. Crear horario de estudio (Pomodoro)")
        print("  4. Iniciar scheduler")
        print("  5. Detener scheduler")
        print("  0. Volver")
        
        choice = get_user_input("\nElige una opción: ", int, 0)
        
        if choice == 1:
            time_str = get_user_input("Hora (HH:MM): ", str)
            message = get_user_input("Mensaje: ", str)
            self.scheduler.add_reminder(time_str, message)
        
        elif choice == 2:
            reminders = self.scheduler.list_reminders()
            if not reminders:
                print_info("No hay recordatorios activos")
            else:
                print(f"\n{Fore.CYAN}Recordatorios activos:{Style.RESET_ALL}\n")
                for i, rem in enumerate(reminders, 1):
                    print(f"{i}. {rem.get('time', 'N/A')} - {rem.get('message', 'N/A')}")
        
        elif choice == 3:
            start_time = get_user_input("Hora de inicio (HH:MM): ", str, "09:00")
            sessions = get_user_input("Número de sesiones: ", int, 4)
            self.scheduler.create_study_schedule(start_time=start_time, sessions=sessions)
        
        elif choice == 4:
            self.scheduler.start(blocking=False)
        
        elif choice == 5:
            self.scheduler.stop()
        
        pause()
    
    def show_statistics(self):
        """Muestra estadísticas."""
        clear_screen()
        print_header("📊 ESTADÍSTICAS")
        
        # Estadísticas de Notion
        if self.notion.is_configured():
            print(f"{Fore.CYAN}📝 Tareas de Notion:{Style.RESET_ALL}\n")
            stats = self.notion.get_statistics()
            
            print(f"  Total: {stats['total']}")
            print(f"  Pendientes: {Fore.YELLOW}{stats['pending']}{Style.RESET_ALL}")
            print(f"  En progreso: {Fore.BLUE}{stats['in_progress']}{Style.RESET_ALL}")
            print(f"  Completadas: {Fore.GREEN}{stats['completed']}{Style.RESET_ALL}")
            print(f"  Alta prioridad: {Fore.RED}{stats['high_priority']}{Style.RESET_ALL}")
            print(f"  Vencidas: {Fore.RED}{stats['overdue']}{Style.RESET_ALL}")
        else:
            print_warning("Notion no configurado")
        
        print()
        
        # Estadísticas de Drive
        if self.drive.is_configured():
            print(f"{Fore.CYAN}📁 Google Drive:{Style.RESET_ALL}\n")
            recent_files = self.drive.get_recent_files(days=7)
            print(f"  Archivos modificados (últimos 7 días): {len(recent_files)}")
        else:
            print_warning("Google Drive no configurado")
        
        print()
        
        # Recordatorios
        reminders = self.scheduler.list_reminders()
        print(f"{Fore.CYAN}⏰ Recordatorios:{Style.RESET_ALL}\n")
        print(f"  Activos: {len(reminders)}")
        
        next_run = self.scheduler.get_next_run()
        if next_run:
            print(f"  Próximo: {next_run}")
        
        pause()
    
    def sync_all(self):
        """Sincroniza todos los servicios."""
        clear_screen()
        print_header("🔄 SINCRONIZACIÓN")
        
        print_info("Iniciando sincronización...\n")
        
        # Sincronizar Notion
        if self.notion.is_configured():
            print_info("Sincronizando con Notion...")
            if self.notion.test_connection():
                tasks = self.notion.get_all_tasks()
                print_success(f"✓ Notion: {len(tasks)} tareas sincronizadas")
            else:
                print_error("✗ Error al sincronizar Notion")
        else:
            print_warning("⊘ Notion no configurado")
        
        print()
        
        # Sincronizar Drive
        if self.drive.is_configured():
            print_info("Sincronizando con Google Drive...")
            if self.drive.test_connection():
                files = self.drive.list_files(max_results=10)
                print_success(f"✓ Drive: {len(files)} archivos recientes")
            else:
                print_error("✗ Error al sincronizar Drive")
        else:
            print_warning("⊘ Google Drive no configurado")
        
        print()
        print_success("Sincronización completada")
        
        pause()
    
    def show_configuration(self):
        """Muestra el estado de la configuración."""
        clear_screen()
        print_header("⚙️  CONFIGURACIÓN")
        
        # Validar variables de entorno
        required_vars = [
            'NOTION_API_KEY',
            'NOTION_DATABASE_ID',
            'GOOGLE_DRIVE_FOLDER_ID'
        ]
        
        env_status = validate_env_variables(required_vars)
        
        print(f"{Fore.CYAN}Estado de configuración:{Style.RESET_ALL}\n")
        
        for var, is_set in env_status.items():
            status = f"{Fore.GREEN}✓ Configurado{Style.RESET_ALL}" if is_set else f"{Fore.RED}✗ No configurado{Style.RESET_ALL}"
            print(f"  {var}: {status}")
        
        print(f"\n{Fore.CYAN}Módulos:{Style.RESET_ALL}\n")
        print(f"  Notion API: {'✓ Activo' if self.notion.is_configured() else '✗ Inactivo'}")
        print(f"  Google Drive API: {'✓ Activo' if self.drive.is_configured() else '✗ Inactivo'}")
        print(f"  Scheduler: {'✓ Activo' if self.scheduler.is_running else '✗ Inactivo'}")
        
        print(f"\n{Fore.YELLOW}Para configurar, edita el archivo .env en la raíz del proyecto{Style.RESET_ALL}")
        
        pause()
    
    def show_help(self):
        """Muestra ayuda."""
        clear_screen()
        print_header("ℹ️  AYUDA")
        
        print(f"{Fore.CYAN}AutoClass Helper v1.0{Style.RESET_ALL}\n")
        print("Esta aplicación te ayuda a gestionar tareas y archivos de estudio.")
        print("\n📝 Notion:")
        print("  - Ver y crear tareas")
        print("  - Filtrar por prioridad y estado")
        print("  - Estadísticas de progreso")
        print("\n📁 Google Drive:")
        print("  - Listar archivos recientes")
        print("  - Buscar archivos")
        print("  - Ver archivos por tipo")
        print("\n⏰ Recordatorios:")
        print("  - Programar recordatorios diarios")
        print("  - Alertas de tareas próximas")
        print("  - Horarios de estudio (Pomodoro)")
        print(f"\n{Fore.YELLOW}Para más información, consulta el README.md{Style.RESET_ALL}")
        
        pause()
    
    def run(self):
        """Ejecuta el loop principal de la aplicación."""
        self.show_banner()
        
        # Verificar configuración inicial
        if not self.notion.is_configured() and not self.drive.is_configured():
            print_warning("⚠️  No hay servicios configurados")
            print_info("Configura al menos Notion o Google Drive en el archivo .env")
            print_info("Consulta el README.md para instrucciones detalladas\n")
            pause()
        
        while self.running:
            self.show_menu()
            
            try:
                choice = get_user_input("Elige una opción (0-9): ", int, 0)
                
                if choice == 1:
                    self.view_notion_tasks()
                elif choice == 2:
                    self.view_drive_files()
                elif choice == 3:
                    self.add_task()
                elif choice == 4:
                    self.search_drive_files()
                elif choice == 5:
                    self.configure_reminders()
                elif choice == 6:
                    self.show_statistics()
                elif choice == 7:
                    self.sync_all()
                elif choice == 8:
                    self.show_configuration()
                elif choice == 9:
                    self.show_help()
                elif choice == 0:
                    self.exit_app()
                else:
                    print_warning("Opción no válida")
                    pause()
            
            except KeyboardInterrupt:
                print("\n")
                self.exit_app()
            except Exception as e:
                print_error(f"Error inesperado: {e}")
                self.logger.error(f"Error en loop principal: {e}", exc_info=True)
                pause()
    
    def exit_app(self):
        """Cierra la aplicación."""
        clear_screen()
        print_header("👋 HASTA PRONTO")
        
        # Detener scheduler si está activo
        if self.scheduler.is_running:
            print_info("Deteniendo scheduler...")
            self.scheduler.stop()
        
        print_success("Gracias por usar AutoClass Helper")
        print(f"{Fore.YELLOW}Desarrollado por Rubén García{Style.RESET_ALL}\n")
        
        self.logger.info("Aplicación cerrada")
        self.running = False
        sys.exit(0)


def main():
    """Función principal."""
    try:
        app = AutoClassHelper()
        app.run()
    except Exception as e:
        print_error(f"Error fatal: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
