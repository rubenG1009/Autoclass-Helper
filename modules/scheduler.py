"""
Scheduler Module - Sistema de recordatorios y tareas programadas

Este módulo gestiona:
- Recordatorios programados por hora
- Notificaciones de tareas próximas a vencer
- Sincronización automática con Notion y Drive
- Ejecución de tareas en segundo plano
"""

import os
import logging
import schedule
import time
from datetime import datetime, timedelta
from typing import Callable, List, Dict, Any, Optional
from threading import Thread

from utils.helpers import (
    print_info, print_success, print_warning, 
    format_datetime, get_days_until
)


class TaskScheduler:
    """
    Clase para gestionar tareas programadas y recordatorios.
    
    Attributes:
        logger: Logger para registrar operaciones
        reminders: Lista de recordatorios activos
        is_running: Estado del scheduler
        thread: Thread para ejecución en segundo plano
    """
    
    def __init__(self):
        """Inicializa el scheduler."""
        self.logger = logging.getLogger('AutoClassHelper.Scheduler')
        self.reminders = []
        self.is_running = False
        self.thread = None
        
        # Configuración desde variables de entorno
        self.reminder_time = os.getenv('REMINDER_TIME', '09:00')
        self.timezone = os.getenv('TIMEZONE', 'Europe/Madrid')
        
        self.logger.info("Scheduler inicializado")
    
    def add_reminder(self, time_str: str, message: str, 
                    callback: Optional[Callable] = None) -> bool:
        """
        Añade un recordatorio diario a una hora específica.
        
        Args:
            time_str: Hora en formato HH:MM (ej: "09:00")
            message: Mensaje del recordatorio
            callback: Función opcional a ejecutar
        
        Returns:
            True si se añadió exitosamente
        """
        try:
            # Validar formato de hora
            datetime.strptime(time_str, '%H:%M')
            
            # Crear función de recordatorio
            def reminder_job():
                print_info(f"🔔 Recordatorio: {message}")
                self.logger.info(f"Recordatorio ejecutado: {message}")
                if callback:
                    callback()
            
            # Programar tarea diaria
            schedule.every().day.at(time_str).do(reminder_job)
            
            # Guardar en lista de recordatorios
            self.reminders.append({
                'time': time_str,
                'message': message,
                'created': datetime.now()
            })
            
            print_success(f"Recordatorio programado para las {time_str}: {message}")
            self.logger.info(f"Recordatorio añadido: {time_str} - {message}")
            return True
        
        except ValueError:
            print_warning(f"Formato de hora inválido: {time_str}. Usa HH:MM")
            return False
    
    def add_task_reminder(self, task_name: str, due_date: str, 
                         days_before: int = 1) -> bool:
        """
        Añade un recordatorio para una tarea específica.
        
        Args:
            task_name: Nombre de la tarea
            due_date: Fecha de vencimiento (YYYY-MM-DD)
            days_before: Días de anticipación para el recordatorio
        
        Returns:
            True si se añadió exitosamente
        """
        try:
            # Parsear fecha de vencimiento
            due = datetime.fromisoformat(due_date)
            reminder_date = due - timedelta(days=days_before)
            
            # Si la fecha ya pasó, no crear recordatorio
            if reminder_date < datetime.now():
                print_warning(f"La fecha de recordatorio ya pasó para '{task_name}'")
                return False
            
            # Crear mensaje
            message = f"Tarea '{task_name}' vence en {days_before} día(s)"
            
            # Programar recordatorio
            def task_reminder():
                print_info(f"⏰ {message}")
                self.logger.info(f"Recordatorio de tarea: {task_name}")
            
            # Programar para la fecha específica
            schedule.every().day.at(self.reminder_time).do(
                self._check_and_remind, 
                target_date=reminder_date.date(),
                callback=task_reminder
            )
            
            self.reminders.append({
                'type': 'task',
                'task_name': task_name,
                'due_date': due_date,
                'reminder_date': reminder_date.isoformat(),
                'created': datetime.now()
            })
            
            print_success(f"Recordatorio de tarea programado: {task_name}")
            return True
        
        except ValueError as e:
            print_warning(f"Error al crear recordatorio: {e}")
            return False
    
    def _check_and_remind(self, target_date, callback: Callable) -> None:
        """
        Verifica si hoy es la fecha objetivo y ejecuta el callback.
        
        Args:
            target_date: Fecha objetivo
            callback: Función a ejecutar
        """
        if datetime.now().date() == target_date:
            callback()
    
    def schedule_daily_sync(self, sync_callback: Callable, time_str: str = "08:00") -> None:
        """
        Programa una sincronización diaria con Notion/Drive.
        
        Args:
            sync_callback: Función de sincronización
            time_str: Hora de sincronización (HH:MM)
        """
        def sync_job():
            print_info("🔄 Iniciando sincronización automática...")
            self.logger.info("Sincronización automática iniciada")
            try:
                sync_callback()
                print_success("Sincronización completada")
            except Exception as e:
                print_warning(f"Error en sincronización: {e}")
                self.logger.error(f"Error en sincronización: {e}")
        
        schedule.every().day.at(time_str).do(sync_job)
        print_success(f"Sincronización diaria programada a las {time_str}")
        self.logger.info(f"Sincronización programada: {time_str}")
    
    def schedule_periodic_check(self, check_callback: Callable, 
                               interval_minutes: int = 30) -> None:
        """
        Programa verificaciones periódicas.
        
        Args:
            check_callback: Función de verificación
            interval_minutes: Intervalo en minutos
        """
        def check_job():
            try:
                check_callback()
            except Exception as e:
                self.logger.error(f"Error en verificación periódica: {e}")
        
        schedule.every(interval_minutes).minutes.do(check_job)
        print_success(f"Verificación periódica cada {interval_minutes} minutos")
        self.logger.info(f"Verificación periódica: cada {interval_minutes} min")
    
    def start(self, blocking: bool = False) -> None:
        """
        Inicia el scheduler.
        
        Args:
            blocking: Si True, bloquea el thread principal
        """
        if self.is_running:
            print_warning("El scheduler ya está en ejecución")
            return
        
        self.is_running = True
        print_success("Scheduler iniciado")
        self.logger.info("Scheduler iniciado")
        
        if blocking:
            # Modo bloqueante (para testing)
            self._run_scheduler()
        else:
            # Modo no bloqueante (en segundo plano)
            self.thread = Thread(target=self._run_scheduler, daemon=True)
            self.thread.start()
            print_info("Scheduler ejecutándose en segundo plano")
    
    def _run_scheduler(self) -> None:
        """Ejecuta el loop del scheduler."""
        while self.is_running:
            schedule.run_pending()
            time.sleep(1)
    
    def stop(self) -> None:
        """Detiene el scheduler."""
        if not self.is_running:
            print_warning("El scheduler no está en ejecución")
            return
        
        self.is_running = False
        print_success("Scheduler detenido")
        self.logger.info("Scheduler detenido")
        
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=2)
    
    def list_reminders(self) -> List[Dict[str, Any]]:
        """
        Lista todos los recordatorios activos.
        
        Returns:
            Lista de recordatorios
        """
        return self.reminders.copy()
    
    def clear_reminders(self) -> None:
        """Limpia todos los recordatorios programados."""
        schedule.clear()
        self.reminders.clear()
        print_success("Todos los recordatorios han sido eliminados")
        self.logger.info("Recordatorios limpiados")
    
    def get_next_run(self) -> Optional[str]:
        """
        Obtiene la próxima tarea programada.
        
        Returns:
            Hora de la próxima ejecución o None
        """
        jobs = schedule.get_jobs()
        if not jobs:
            return None
        
        next_job = min(jobs, key=lambda j: j.next_run)
        return format_datetime(next_job.next_run)
    
    def check_upcoming_tasks(self, tasks: List[Dict[str, Any]], 
                            days_threshold: int = 3) -> List[Dict[str, Any]]:
        """
        Verifica tareas que vencen pronto.
        
        Args:
            tasks: Lista de tareas
            days_threshold: Días de anticipación
        
        Returns:
            Lista de tareas próximas a vencer
        """
        upcoming = []
        
        for task in tasks:
            due_date = task.get('due_date')
            if not due_date:
                continue
            
            days_left = get_days_until(due_date)
            
            if days_left is not None and 0 <= days_left <= days_threshold:
                task_copy = task.copy()
                task_copy['days_left'] = days_left
                upcoming.append(task_copy)
        
        # Ordenar por días restantes
        upcoming.sort(key=lambda x: x['days_left'])
        
        return upcoming
    
    def notify_upcoming_tasks(self, tasks: List[Dict[str, Any]]) -> None:
        """
        Notifica sobre tareas próximas a vencer.
        
        Args:
            tasks: Lista de tareas
        """
        upcoming = self.check_upcoming_tasks(tasks)
        
        if not upcoming:
            print_info("No hay tareas próximas a vencer")
            return
        
        print_info(f"\n📋 Tienes {len(upcoming)} tarea(s) próxima(s) a vencer:")
        
        for task in upcoming:
            days = task['days_left']
            if days == 0:
                urgency = "¡HOY!"
            elif days == 1:
                urgency = "mañana"
            else:
                urgency = f"en {days} días"
            
            print(f"  • {task['title']} - Vence {urgency}")
        
        self.logger.info(f"Notificadas {len(upcoming)} tareas próximas")
    
    def create_study_schedule(self, start_time: str = "09:00", 
                             study_duration: int = 50,
                             break_duration: int = 10,
                             sessions: int = 4) -> None:
        """
        Crea un horario de estudio tipo Pomodoro.
        
        Args:
            start_time: Hora de inicio (HH:MM)
            study_duration: Duración de estudio en minutos
            break_duration: Duración de descanso en minutos
            sessions: Número de sesiones
        """
        try:
            start = datetime.strptime(start_time, '%H:%M')
            current_time = start
            
            print_info(f"\n📚 Horario de estudio creado ({sessions} sesiones):")
            
            for i in range(sessions):
                # Sesión de estudio
                study_time = current_time.strftime('%H:%M')
                print(f"  {i+1}. Estudiar: {study_time} ({study_duration} min)")
                
                # Programar recordatorio de inicio
                def study_reminder(session=i+1):
                    print_info(f"📚 Sesión {session}: ¡Hora de estudiar!")
                
                schedule.every().day.at(study_time).do(study_reminder)
                
                # Calcular tiempo de descanso
                current_time += timedelta(minutes=study_duration)
                break_time = current_time.strftime('%H:%M')
                
                if i < sessions - 1:  # No descanso después de la última sesión
                    print(f"     Descanso: {break_time} ({break_duration} min)")
                    
                    def break_reminder():
                        print_info("☕ ¡Hora de descansar!")
                    
                    schedule.every().day.at(break_time).do(break_reminder)
                    current_time += timedelta(minutes=break_duration)
            
            print_success("Horario de estudio programado exitosamente")
            self.logger.info(f"Horario de estudio creado: {sessions} sesiones")
        
        except ValueError as e:
            print_warning(f"Error al crear horario: {e}")
