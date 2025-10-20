"""
Notion API Module - Gestión de tareas y bases de datos en Notion

Este módulo maneja toda la interacción con la API de Notion, permitiendo:
- Leer tareas de una base de datos
- Crear nuevas tareas
- Actualizar el estado de tareas existentes
- Filtrar tareas por estado, fecha, prioridad, etc.
"""

import os
import logging
from typing import List, Dict, Optional, Any
from datetime import datetime
from notion_client import Client
from notion_client.errors import APIResponseError

from utils.helpers import print_error, print_success, print_warning, format_date


class NotionAPI:
    """
    Clase para interactuar con la API de Notion.
    
    Attributes:
        client: Cliente de Notion inicializado
        database_id: ID de la base de datos de Notion
        logger: Logger para registrar operaciones
    """
    
    def __init__(self):
        """Inicializa el cliente de Notion con las credenciales del .env"""
        self.logger = logging.getLogger('AutoClassHelper.NotionAPI')
        
        # Obtener credenciales desde variables de entorno
        self.api_key = os.getenv('NOTION_API_KEY')
        self.database_id = os.getenv('NOTION_DATABASE_ID')
        
        # Validar credenciales
        if not self.api_key or not self.database_id:
            self.logger.warning("Credenciales de Notion no configuradas")
            self.client = None
            return
        
        try:
            # Inicializar cliente de Notion
            self.client = Client(auth=self.api_key)
            self.logger.info("Cliente de Notion inicializado correctamente")
        except Exception as e:
            self.logger.error(f"Error al inicializar cliente de Notion: {e}")
            self.client = None
    
    def is_configured(self) -> bool:
        """
        Verifica si el módulo está correctamente configurado.
        
        Returns:
            True si está configurado, False en caso contrario
        """
        return self.client is not None
    
    def test_connection(self) -> bool:
        """
        Prueba la conexión con Notion.
        
        Returns:
            True si la conexión es exitosa, False en caso contrario
        """
        if not self.is_configured():
            print_error("Notion no está configurado. Revisa tu archivo .env")
            return False
        
        try:
            # Intentar obtener información de la base de datos
            self.client.databases.retrieve(database_id=self.database_id)
            print_success("Conexión con Notion exitosa")
            self.logger.info("Conexión con Notion verificada")
            return True
        except APIResponseError as e:
            print_error(f"Error de conexión con Notion: {e}")
            self.logger.error(f"Error al conectar con Notion: {e}")
            return False
    
    def get_all_tasks(self) -> List[Dict[str, Any]]:
        """
        Obtiene todas las tareas de la base de datos de Notion.
        
        Returns:
            Lista de diccionarios con información de las tareas
        """
        if not self.is_configured():
            print_warning("Notion no está configurado")
            return []
        
        try:
            # Consultar la base de datos
            response = self.client.databases.query(database_id=self.database_id)
            
            # Procesar resultados
            tasks = []
            for page in response.get('results', []):
                task = self._parse_task(page)
                if task:
                    tasks.append(task)
            
            self.logger.info(f"Se obtuvieron {len(tasks)} tareas de Notion")
            return tasks
        
        except APIResponseError as e:
            print_error(f"Error al obtener tareas: {e}")
            self.logger.error(f"Error al consultar base de datos: {e}")
            return []
    
    def get_pending_tasks(self) -> List[Dict[str, Any]]:
        """
        Obtiene solo las tareas pendientes (no completadas).
        
        Returns:
            Lista de tareas pendientes
        """
        if not self.is_configured():
            return []
        
        try:
            # Filtro para tareas no completadas
            filter_params = {
                "filter": {
                    "property": "Estado",
                    "status": {
                        "does_not_equal": "Completada"
                    }
                }
            }
            
            response = self.client.databases.query(
                database_id=self.database_id,
                **filter_params
            )
            
            tasks = []
            for page in response.get('results', []):
                task = self._parse_task(page)
                if task:
                    tasks.append(task)
            
            self.logger.info(f"Se obtuvieron {len(tasks)} tareas pendientes")
            return tasks
        
        except APIResponseError as e:
            # Si falla el filtro, intentar obtener todas y filtrar manualmente
            self.logger.warning(f"Error con filtro, obteniendo todas las tareas: {e}")
            all_tasks = self.get_all_tasks()
            return [t for t in all_tasks if t.get('status') != 'Completada']
    
    def get_tasks_by_priority(self, priority: str) -> List[Dict[str, Any]]:
        """
        Obtiene tareas filtradas por prioridad.
        
        Args:
            priority: Nivel de prioridad (Alta, Media, Baja)
        
        Returns:
            Lista de tareas con la prioridad especificada
        """
        all_tasks = self.get_all_tasks()
        return [t for t in all_tasks if t.get('priority', '').lower() == priority.lower()]
    
    def create_task(self, title: str, description: str = "", 
                   due_date: Optional[str] = None, 
                   priority: str = "Media") -> bool:
        """
        Crea una nueva tarea en Notion.
        
        Args:
            title: Título de la tarea
            description: Descripción detallada
            due_date: Fecha de vencimiento (formato YYYY-MM-DD)
            priority: Prioridad (Alta, Media, Baja)
        
        Returns:
            True si se creó exitosamente, False en caso contrario
        """
        if not self.is_configured():
            print_warning("Notion no está configurado")
            return False
        
        try:
            # Construir propiedades de la página
            properties = {
                "Nombre": {
                    "title": [
                        {
                            "text": {
                                "content": title
                            }
                        }
                    ]
                },
                "Estado": {
                    "status": {
                        "name": "Pendiente"
                    }
                },
                "Prioridad": {
                    "select": {
                        "name": priority
                    }
                }
            }
            
            # Añadir fecha de vencimiento si se proporciona
            if due_date:
                properties["Fecha"] = {
                    "date": {
                        "start": due_date
                    }
                }
            
            # Crear la página en Notion
            new_page = self.client.pages.create(
                parent={"database_id": self.database_id},
                properties=properties
            )
            
            # Añadir descripción si se proporciona
            if description:
                self.client.blocks.children.append(
                    block_id=new_page['id'],
                    children=[
                        {
                            "object": "block",
                            "type": "paragraph",
                            "paragraph": {
                                "rich_text": [
                                    {
                                        "type": "text",
                                        "text": {
                                            "content": description
                                        }
                                    }
                                ]
                            }
                        }
                    ]
                )
            
            print_success(f"Tarea '{title}' creada exitosamente")
            self.logger.info(f"Nueva tarea creada: {title}")
            return True
        
        except APIResponseError as e:
            print_error(f"Error al crear tarea: {e}")
            self.logger.error(f"Error al crear tarea: {e}")
            return False
    
    def update_task_status(self, page_id: str, new_status: str) -> bool:
        """
        Actualiza el estado de una tarea.
        
        Args:
            page_id: ID de la página en Notion
            new_status: Nuevo estado (Pendiente, En Progreso, Completada)
        
        Returns:
            True si se actualizó exitosamente, False en caso contrario
        """
        if not self.is_configured():
            return False
        
        try:
            self.client.pages.update(
                page_id=page_id,
                properties={
                    "Estado": {
                        "status": {
                            "name": new_status
                        }
                    }
                }
            )
            
            print_success(f"Estado actualizado a '{new_status}'")
            self.logger.info(f"Tarea {page_id} actualizada a {new_status}")
            return True
        
        except APIResponseError as e:
            print_error(f"Error al actualizar tarea: {e}")
            self.logger.error(f"Error al actualizar tarea: {e}")
            return False
    
    def _parse_task(self, page: Dict) -> Optional[Dict[str, Any]]:
        """
        Parsea una página de Notion a un diccionario simplificado.
        
        Args:
            page: Objeto de página de Notion
        
        Returns:
            Diccionario con información de la tarea o None si hay error
        """
        try:
            properties = page.get('properties', {})
            
            # Extraer título
            title_prop = properties.get('Nombre', {}) or properties.get('Name', {})
            title = ''
            if title_prop.get('title'):
                title = title_prop['title'][0]['text']['content']
            
            # Extraer estado
            status_prop = properties.get('Estado', {}) or properties.get('Status', {})
            status = status_prop.get('status', {}).get('name', 'Sin estado')
            
            # Extraer prioridad
            priority_prop = properties.get('Prioridad', {}) or properties.get('Priority', {})
            priority = priority_prop.get('select', {}).get('name', 'Media')
            
            # Extraer fecha
            date_prop = properties.get('Fecha', {}) or properties.get('Date', {})
            due_date = None
            if date_prop.get('date'):
                due_date = date_prop['date'].get('start')
            
            return {
                'id': page['id'],
                'title': title,
                'status': status,
                'priority': priority,
                'due_date': due_date,
                'url': page['url'],
                'created_time': page.get('created_time'),
                'last_edited_time': page.get('last_edited_time')
            }
        
        except Exception as e:
            self.logger.error(f"Error al parsear tarea: {e}")
            return None
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Obtiene estadísticas sobre las tareas.
        
        Returns:
            Diccionario con estadísticas
        """
        tasks = self.get_all_tasks()
        
        if not tasks:
            return {
                'total': 0,
                'pending': 0,
                'in_progress': 0,
                'completed': 0,
                'high_priority': 0,
                'overdue': 0
            }
        
        stats = {
            'total': len(tasks),
            'pending': 0,
            'in_progress': 0,
            'completed': 0,
            'high_priority': 0,
            'overdue': 0
        }
        
        today = datetime.now().date()
        
        for task in tasks:
            # Contar por estado
            status = task.get('status', '').lower()
            if 'pendiente' in status or 'pending' in status:
                stats['pending'] += 1
            elif 'progreso' in status or 'progress' in status:
                stats['in_progress'] += 1
            elif 'completada' in status or 'completed' in status:
                stats['completed'] += 1
            
            # Contar prioridad alta
            if task.get('priority', '').lower() in ['alta', 'high']:
                stats['high_priority'] += 1
            
            # Contar vencidas
            due_date = task.get('due_date')
            if due_date:
                try:
                    due = datetime.fromisoformat(due_date.replace('Z', '+00:00')).date()
                    if due < today and status != 'completada':
                        stats['overdue'] += 1
                except:
                    pass
        
        return stats
