"""
Google Drive API Module - Gestión de archivos en Google Drive

Este módulo maneja la interacción con Google Drive API, permitiendo:
- Listar archivos en una carpeta específica
- Buscar archivos por nombre o tipo
- Descargar archivos
- Subir archivos
- Organizar archivos por categorías
"""

import os
import io
import logging
import pickle
from typing import List, Dict, Optional, Any
from datetime import datetime

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload

from utils.helpers import (
    print_error, print_success, print_warning, 
    format_file_size, print_info
)


# Scopes necesarios para Google Drive
SCOPES = ['https://www.googleapis.com/auth/drive.readonly',
          'https://www.googleapis.com/auth/drive.file']


class GoogleDriveAPI:
    """
    Clase para interactuar con Google Drive API.
    
    Attributes:
        service: Servicio de Google Drive
        folder_id: ID de la carpeta principal en Drive
        logger: Logger para registrar operaciones
    """
    
    def __init__(self):
        """Inicializa el cliente de Google Drive."""
        self.logger = logging.getLogger('AutoClassHelper.GoogleDrive')
        self.service = None
        self.folder_id = os.getenv('GOOGLE_DRIVE_FOLDER_ID')
        
        # Intentar autenticar
        self._authenticate()
    
    def _authenticate(self) -> None:
        """
        Autentica con Google Drive usando OAuth 2.0.
        
        Busca credenciales guardadas o inicia el flujo de autenticación.
        """
        creds = None
        token_file = 'token.pickle'
        credentials_file = 'credentials.json'
        
        # Verificar si existe token guardado
        if os.path.exists(token_file):
            with open(token_file, 'rb') as token:
                creds = pickle.load(token)
        
        # Si no hay credenciales válidas, autenticar
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                try:
                    creds.refresh(Request())
                    self.logger.info("Token de Google Drive refrescado")
                except Exception as e:
                    self.logger.error(f"Error al refrescar token: {e}")
                    creds = None
            
            # Si aún no hay credenciales, iniciar flujo OAuth
            if not creds:
                if not os.path.exists(credentials_file):
                    self.logger.warning(
                        "Archivo credentials.json no encontrado. "
                        "Descárgalo desde Google Cloud Console"
                    )
                    return
                
                try:
                    flow = InstalledAppFlow.from_client_secrets_file(
                        credentials_file, SCOPES
                    )
                    creds = flow.run_local_server(port=0)
                    self.logger.info("Autenticación con Google Drive exitosa")
                    
                    # Guardar credenciales para futuros usos
                    with open(token_file, 'wb') as token:
                        pickle.dump(creds, token)
                
                except Exception as e:
                    self.logger.error(f"Error en autenticación: {e}")
                    return
        
        # Crear servicio de Drive
        try:
            self.service = build('drive', 'v3', credentials=creds)
            self.logger.info("Servicio de Google Drive inicializado")
        except Exception as e:
            self.logger.error(f"Error al crear servicio de Drive: {e}")
    
    def is_configured(self) -> bool:
        """
        Verifica si el módulo está correctamente configurado.
        
        Returns:
            True si está configurado, False en caso contrario
        """
        return self.service is not None
    
    def test_connection(self) -> bool:
        """
        Prueba la conexión con Google Drive.
        
        Returns:
            True si la conexión es exitosa, False en caso contrario
        """
        if not self.is_configured():
            print_error("Google Drive no está configurado")
            return False
        
        try:
            # Intentar listar archivos (máximo 1)
            results = self.service.files().list(
                pageSize=1,
                fields="files(id, name)"
            ).execute()
            
            print_success("Conexión con Google Drive exitosa")
            self.logger.info("Conexión con Google Drive verificada")
            return True
        
        except HttpError as e:
            print_error(f"Error de conexión con Google Drive: {e}")
            self.logger.error(f"Error al conectar con Drive: {e}")
            return False
    
    def list_files(self, folder_id: Optional[str] = None, 
                   max_results: int = 50) -> List[Dict[str, Any]]:
        """
        Lista archivos en una carpeta de Google Drive.
        
        Args:
            folder_id: ID de la carpeta (usa self.folder_id si es None)
            max_results: Número máximo de resultados
        
        Returns:
            Lista de diccionarios con información de archivos
        """
        if not self.is_configured():
            print_warning("Google Drive no está configurado")
            return []
        
        folder_id = folder_id or self.folder_id
        
        try:
            # Construir query
            query = f"'{folder_id}' in parents and trashed=false" if folder_id else "trashed=false"
            
            # Listar archivos
            results = self.service.files().list(
                q=query,
                pageSize=max_results,
                fields="files(id, name, mimeType, size, modifiedTime, webViewLink, iconLink)",
                orderBy="modifiedTime desc"
            ).execute()
            
            files = results.get('files', [])
            
            # Formatear información
            formatted_files = []
            for file in files:
                formatted_files.append({
                    'id': file['id'],
                    'name': file['name'],
                    'type': self._get_file_type(file['mimeType']),
                    'mime_type': file['mimeType'],
                    'size': int(file.get('size', 0)) if file.get('size') else 0,
                    'size_formatted': format_file_size(int(file.get('size', 0))) if file.get('size') else 'N/A',
                    'modified': file['modifiedTime'],
                    'url': file.get('webViewLink', ''),
                    'icon': file.get('iconLink', '')
                })
            
            self.logger.info(f"Se listaron {len(formatted_files)} archivos")
            return formatted_files
        
        except HttpError as e:
            print_error(f"Error al listar archivos: {e}")
            self.logger.error(f"Error al listar archivos: {e}")
            return []
    
    def search_files(self, query: str, max_results: int = 20) -> List[Dict[str, Any]]:
        """
        Busca archivos por nombre.
        
        Args:
            query: Término de búsqueda
            max_results: Número máximo de resultados
        
        Returns:
            Lista de archivos que coinciden con la búsqueda
        """
        if not self.is_configured():
            return []
        
        try:
            # Construir query de búsqueda
            search_query = f"name contains '{query}' and trashed=false"
            
            results = self.service.files().list(
                q=search_query,
                pageSize=max_results,
                fields="files(id, name, mimeType, size, modifiedTime, webViewLink)",
                orderBy="modifiedTime desc"
            ).execute()
            
            files = results.get('files', [])
            
            formatted_files = []
            for file in files:
                formatted_files.append({
                    'id': file['id'],
                    'name': file['name'],
                    'type': self._get_file_type(file['mimeType']),
                    'size_formatted': format_file_size(int(file.get('size', 0))) if file.get('size') else 'N/A',
                    'modified': file['modifiedTime'],
                    'url': file.get('webViewLink', '')
                })
            
            self.logger.info(f"Búsqueda '{query}' retornó {len(formatted_files)} resultados")
            return formatted_files
        
        except HttpError as e:
            print_error(f"Error en búsqueda: {e}")
            self.logger.error(f"Error en búsqueda: {e}")
            return []
    
    def get_files_by_type(self, file_type: str) -> List[Dict[str, Any]]:
        """
        Obtiene archivos filtrados por tipo.
        
        Args:
            file_type: Tipo de archivo (pdf, doc, sheet, slide, image, etc.)
        
        Returns:
            Lista de archivos del tipo especificado
        """
        mime_types = {
            'pdf': 'application/pdf',
            'doc': 'application/vnd.google-apps.document',
            'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            'sheet': 'application/vnd.google-apps.spreadsheet',
            'xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            'slide': 'application/vnd.google-apps.presentation',
            'pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
            'image': 'image/',
            'video': 'video/',
            'audio': 'audio/'
        }
        
        mime_type = mime_types.get(file_type.lower())
        if not mime_type:
            print_warning(f"Tipo de archivo '{file_type}' no reconocido")
            return []
        
        if not self.is_configured():
            return []
        
        try:
            # Construir query según el tipo
            if mime_type.endswith('/'):
                query = f"mimeType contains '{mime_type}' and trashed=false"
            else:
                query = f"mimeType='{mime_type}' and trashed=false"
            
            results = self.service.files().list(
                q=query,
                pageSize=50,
                fields="files(id, name, mimeType, size, modifiedTime, webViewLink)",
                orderBy="modifiedTime desc"
            ).execute()
            
            files = results.get('files', [])
            
            formatted_files = []
            for file in files:
                formatted_files.append({
                    'id': file['id'],
                    'name': file['name'],
                    'type': self._get_file_type(file['mimeType']),
                    'size_formatted': format_file_size(int(file.get('size', 0))) if file.get('size') else 'N/A',
                    'modified': file['modifiedTime'],
                    'url': file.get('webViewLink', '')
                })
            
            return formatted_files
        
        except HttpError as e:
            print_error(f"Error al filtrar por tipo: {e}")
            return []
    
    def download_file(self, file_id: str, destination: str) -> bool:
        """
        Descarga un archivo de Google Drive.
        
        Args:
            file_id: ID del archivo en Drive
            destination: Ruta local donde guardar el archivo
        
        Returns:
            True si se descargó exitosamente, False en caso contrario
        """
        if not self.is_configured():
            return False
        
        try:
            request = self.service.files().get_media(fileId=file_id)
            
            with io.FileIO(destination, 'wb') as fh:
                downloader = MediaIoBaseDownload(fh, request)
                done = False
                
                while not done:
                    status, done = downloader.next_chunk()
                    if status:
                        progress = int(status.progress() * 100)
                        print_info(f"Descarga: {progress}%")
            
            print_success(f"Archivo descargado en: {destination}")
            self.logger.info(f"Archivo {file_id} descargado exitosamente")
            return True
        
        except HttpError as e:
            print_error(f"Error al descargar archivo: {e}")
            self.logger.error(f"Error al descargar: {e}")
            return False
    
    def _get_file_type(self, mime_type: str) -> str:
        """
        Convierte un MIME type a un tipo de archivo legible.
        
        Args:
            mime_type: MIME type del archivo
        
        Returns:
            Tipo de archivo simplificado
        """
        type_mapping = {
            'application/vnd.google-apps.document': 'Google Doc',
            'application/vnd.google-apps.spreadsheet': 'Google Sheet',
            'application/vnd.google-apps.presentation': 'Google Slides',
            'application/vnd.google-apps.folder': 'Carpeta',
            'application/pdf': 'PDF',
            'image/': 'Imagen',
            'video/': 'Video',
            'audio/': 'Audio',
            'text/': 'Texto'
        }
        
        for key, value in type_mapping.items():
            if mime_type.startswith(key):
                return value
        
        return 'Archivo'
    
    def get_recent_files(self, days: int = 7, max_results: int = 20) -> List[Dict[str, Any]]:
        """
        Obtiene archivos modificados recientemente.
        
        Args:
            days: Número de días hacia atrás
            max_results: Número máximo de resultados
        
        Returns:
            Lista de archivos recientes
        """
        if not self.is_configured():
            return []
        
        try:
            # Calcular fecha límite
            from datetime import timedelta
            date_limit = (datetime.now() - timedelta(days=days)).isoformat() + 'Z'
            
            query = f"modifiedTime > '{date_limit}' and trashed=false"
            
            results = self.service.files().list(
                q=query,
                pageSize=max_results,
                fields="files(id, name, mimeType, size, modifiedTime, webViewLink)",
                orderBy="modifiedTime desc"
            ).execute()
            
            files = results.get('files', [])
            
            formatted_files = []
            for file in files:
                formatted_files.append({
                    'id': file['id'],
                    'name': file['name'],
                    'type': self._get_file_type(file['mimeType']),
                    'size_formatted': format_file_size(int(file.get('size', 0))) if file.get('size') else 'N/A',
                    'modified': file['modifiedTime'],
                    'url': file.get('webViewLink', '')
                })
            
            return formatted_files
        
        except HttpError as e:
            print_error(f"Error al obtener archivos recientes: {e}")
            return []
