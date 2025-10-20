"""
Helpers - Funciones auxiliares y utilidades generales

Este módulo contiene funciones de ayuda que se utilizan en todo el proyecto,
incluyendo formateo de fechas, validación de datos, y utilidades de consola.
"""

import os
import logging
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from colorama import Fore, Style, init

# Inicializar colorama para soporte multiplataforma
init(autoreset=True)


def setup_logging(log_level: str = "INFO") -> logging.Logger:
    """
    Configura el sistema de logging para la aplicación.
    
    Args:
        log_level: Nivel de logging (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    
    Returns:
        Logger configurado
    """
    # Crear directorio de logs si no existe
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    # Configurar formato de logs
    log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    date_format = '%Y-%m-%d %H:%M:%S'
    
    # Configurar archivo de log con fecha actual
    log_file = os.path.join(log_dir, f'autoclass_{datetime.now().strftime("%Y%m%d")}.log')
    
    # Configurar logging
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger('AutoClassHelper')
    logger.info("Sistema de logging inicializado correctamente")
    
    return logger


def print_header(title: str, width: int = 50) -> None:
    """
    Imprime un encabezado formateado en la consola.
    
    Args:
        title: Título a mostrar
        width: Ancho del encabezado
    """
    print(f"\n{Fore.CYAN}{'═' * width}")
    print(f"{title.center(width)}")
    print(f"{'═' * width}{Style.RESET_ALL}\n")


def print_success(message: str) -> None:
    """Imprime un mensaje de éxito en verde."""
    print(f"{Fore.GREEN}✓ {message}{Style.RESET_ALL}")


def print_error(message: str) -> None:
    """Imprime un mensaje de error en rojo."""
    print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")


def print_warning(message: str) -> None:
    """Imprime un mensaje de advertencia en amarillo."""
    print(f"{Fore.YELLOW}⚠ {message}{Style.RESET_ALL}")


def print_info(message: str) -> None:
    """Imprime un mensaje informativo en azul."""
    print(f"{Fore.BLUE}ℹ {message}{Style.RESET_ALL}")


def format_date(date_str: Optional[str], format_output: str = "%d/%m/%Y") -> str:
    """
    Formatea una fecha desde formato ISO a formato legible.
    
    Args:
        date_str: Fecha en formato ISO (YYYY-MM-DD)
        format_output: Formato de salida deseado
    
    Returns:
        Fecha formateada o "Sin fecha" si es None
    """
    if not date_str:
        return "Sin fecha"
    
    try:
        date_obj = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        return date_obj.strftime(format_output)
    except (ValueError, AttributeError):
        return date_str


def format_datetime(dt: datetime, format_output: str = "%d/%m/%Y %H:%M") -> str:
    """
    Formatea un objeto datetime a string.
    
    Args:
        dt: Objeto datetime
        format_output: Formato de salida
    
    Returns:
        Fecha y hora formateada
    """
    return dt.strftime(format_output)


def get_days_until(date_str: str) -> Optional[int]:
    """
    Calcula los días que faltan hasta una fecha.
    
    Args:
        date_str: Fecha en formato ISO
    
    Returns:
        Número de días (negativo si ya pasó) o None si la fecha es inválida
    """
    if not date_str:
        return None
    
    try:
        target_date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        today = datetime.now(target_date.tzinfo)
        delta = (target_date - today).days
        return delta
    except (ValueError, AttributeError):
        return None


def get_priority_color(priority: str) -> str:
    """
    Retorna el color apropiado según la prioridad.
    
    Args:
        priority: Nivel de prioridad (alta, media, baja)
    
    Returns:
        Código de color de colorama
    """
    priority_colors = {
        'alta': Fore.RED,
        'high': Fore.RED,
        'media': Fore.YELLOW,
        'medium': Fore.YELLOW,
        'baja': Fore.GREEN,
        'low': Fore.GREEN
    }
    return priority_colors.get(priority.lower(), Fore.WHITE)


def validate_env_variables(required_vars: list) -> Dict[str, bool]:
    """
    Valida que las variables de entorno requeridas estén configuradas.
    
    Args:
        required_vars: Lista de nombres de variables requeridas
    
    Returns:
        Diccionario con el estado de cada variable
    """
    results = {}
    for var in required_vars:
        value = os.getenv(var)
        results[var] = bool(value and value.strip())
    
    return results


def clear_screen() -> None:
    """Limpia la pantalla de la consola."""
    os.system('cls' if os.name == 'nt' else 'clear')


def pause() -> None:
    """Pausa la ejecución hasta que el usuario presione Enter."""
    input(f"\n{Fore.CYAN}Presiona Enter para continuar...{Style.RESET_ALL}")


def get_user_input(prompt: str, input_type: type = str, default: Any = None) -> Any:
    """
    Solicita entrada del usuario con validación de tipo.
    
    Args:
        prompt: Mensaje a mostrar
        input_type: Tipo de dato esperado
        default: Valor por defecto si no se ingresa nada
    
    Returns:
        Valor ingresado convertido al tipo especificado
    """
    while True:
        try:
            user_input = input(f"{Fore.CYAN}{prompt}{Style.RESET_ALL}").strip()
            
            if not user_input and default is not None:
                return default
            
            if input_type == bool:
                return user_input.lower() in ['s', 'si', 'sí', 'y', 'yes', '1', 'true']
            
            return input_type(user_input)
        
        except ValueError:
            print_error(f"Por favor, ingresa un valor válido de tipo {input_type.__name__}")
        except KeyboardInterrupt:
            print_warning("\nOperación cancelada por el usuario")
            return default


def create_data_directory() -> None:
    """Crea el directorio de datos si no existe."""
    data_dir = "data"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print_success(f"Directorio '{data_dir}' creado correctamente")


def truncate_text(text: str, max_length: int = 50) -> str:
    """
    Trunca un texto si excede la longitud máxima.
    
    Args:
        text: Texto a truncar
        max_length: Longitud máxima
    
    Returns:
        Texto truncado con "..." si es necesario
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def format_file_size(size_bytes: int) -> str:
    """
    Formatea un tamaño de archivo en bytes a formato legible.
    
    Args:
        size_bytes: Tamaño en bytes
    
    Returns:
        Tamaño formateado (ej: "1.5 MB")
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} PB"


def get_status_icon(status: str) -> str:
    """
    Retorna un icono según el estado de una tarea.
    
    Args:
        status: Estado de la tarea
    
    Returns:
        Icono correspondiente
    """
    status_icons = {
        'pendiente': '⏳',
        'pending': '⏳',
        'en_progreso': '🔄',
        'in_progress': '🔄',
        'completada': '✅',
        'completed': '✅',
        'cancelada': '❌',
        'cancelled': '❌'
    }
    return status_icons.get(status.lower(), '📝')
