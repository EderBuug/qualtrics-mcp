"""Herramientas MCP para gestión de librerías de Qualtrics."""

from datetime import datetime
from typing import Any

from ..api.client import QualtricsClient
from ..config import get_config


def listar_librerias() -> dict[str, Any]:
    """
    Obtiene la lista completa de librerías disponibles en Qualtrics.

    Returns:
        Dict con información de todas las librerías disponibles
    """
    try:
        config = get_config()

        if not config:
            return {
                "estado": "no_configurado",
                "mensaje": "Credenciales no configuradas. Usa configurar_credenciales primero.",
                "timestamp": datetime.now().isoformat(),
            }

        with QualtricsClient(config) as client:
            libraries = client.get_libraries()

        # Formatear librerías
        libraries_formatted = []
        for lib in libraries:
            libraries_formatted.append(
                {
                    "library_id": lib.get("libraryId", ""),
                    "nombre_libreria": lib.get("libraryName", ""),
                    "tipo": lib.get("libraryType", ""),
                    "fecha_creacion": lib.get("creationDate", ""),
                    "fecha_modificacion": lib.get("lastModified", ""),
                }
            )

        return {
            "estado": "exito",
            "total_librerias": len(libraries_formatted),
            "librerias": libraries_formatted,
            "timestamp": datetime.now().isoformat(),
        }

    except Exception as e:
        return {
            "estado": "error",
            "mensaje": f"Error al listar librerías: {str(e)}",
            "timestamp": datetime.now().isoformat(),
        }


def listar_mensajes_libreria(library_id: str) -> dict[str, Any]:
    """
    Obtiene todos los mensajes de una librería específica de Qualtrics.

    Args:
        library_id: ID único de la librería en Qualtrics

    Returns:
        Dict con información de todos los mensajes en la librería
    """
    try:
        config = get_config()

        if not config:
            return {
                "estado": "no_configurado",
                "mensaje": "Credenciales no configuradas",
                "library_id": library_id,
                "timestamp": datetime.now().isoformat(),
            }

        with QualtricsClient(config) as client:
            messages = client.get_library_messages(library_id)

        # Formatear mensajes
        messages_formatted = []
        for msg in messages:
            messages_formatted.append(
                {
                    "message_id": msg.get("id", ""),
                    "descripcion": msg.get("description", ""),
                    "categoria": msg.get("category", ""),
                    "fecha_creacion": msg.get("creationDate", ""),
                    "fecha_modificacion": msg.get("lastModified", ""),
                    "activo": msg.get("isActive", False),
                }
            )

        return {
            "estado": "exito",
            "library_id": library_id,
            "total_mensajes": len(messages_formatted),
            "mensajes": messages_formatted,
            "timestamp": datetime.now().isoformat(),
        }

    except Exception as e:
        return {
            "estado": "error",
            "mensaje": f"Error al listar mensajes: {str(e)}",
            "library_id": library_id,
            "timestamp": datetime.now().isoformat(),
        }


def obtener_mensaje_libreria(library_id: str, message_id: str) -> dict[str, Any]:
    """
    Obtiene la información detallada de un mensaje específico de una librería.

    Args:
        library_id: ID único de la librería en Qualtrics
        message_id: ID único del mensaje en la librería

    Returns:
        Dict con información detallada del mensaje
    """
    try:
        config = get_config()

        if not config:
            return {
                "estado": "no_configurado",
                "mensaje": "Credenciales no configuradas",
                "library_id": library_id,
                "message_id": message_id,
                "timestamp": datetime.now().isoformat(),
            }

        # Validar parámetros
        if not library_id or not library_id.strip():
            return {
                "estado": "error",
                "mensaje": "library_id es requerido y no puede estar vacío",
                "timestamp": datetime.now().isoformat(),
            }

        if not message_id or not message_id.strip():
            return {
                "estado": "error",
                "mensaje": "message_id es requerido y no puede estar vacío",
                "timestamp": datetime.now().isoformat(),
            }

        with QualtricsClient(config) as client:
            message_data = client.get_library_message(library_id, message_id)

        # Extraer información
        categoria = message_data.get("category", "")
        descripcion = message_data.get("description", "")
        mensajes = message_data.get("messages", {})

        # Obtener idiomas disponibles
        idiomas_disponibles = list(mensajes.keys()) if mensajes else []

        # Buscar variables de Qualtrics
        import re

        variables_qualtrics = set()
        variable_pattern = r"\$\{[^}]+\}"

        for _idioma, contenido in mensajes.items():
            if contenido:
                variables_encontradas = re.findall(variable_pattern, contenido)
                variables_qualtrics.update(variables_encontradas)

        # Preparar respuesta
        resultado = {
            "estado": "exito",
            "library_id": library_id,
            "message_id": message_id,
            "categoria": categoria,
            "descripcion": descripcion,
            "idiomas_disponibles": idiomas_disponibles,
            "total_idiomas": len(idiomas_disponibles),
            "mensajes": mensajes,
            "variables_qualtrics": sorted(variables_qualtrics),
            "total_variables": len(variables_qualtrics),
            "timestamp": datetime.now().isoformat(),
        }

        # Agregar fechas si disponibles
        if message_data.get("creationDate"):
            resultado["fecha_creacion"] = message_data.get("creationDate")

        if message_data.get("lastModified"):
            resultado["fecha_modificacion"] = message_data.get("lastModified")

        if message_data.get("isActive") is not None:
            resultado["activo"] = message_data.get("isActive")

        # Resumen del contenido
        if mensajes and idiomas_disponibles:
            primer_idioma = idiomas_disponibles[0]
            contenido_completo = mensajes[primer_idioma]

            if contenido_completo:
                contenido_truncado = (
                    contenido_completo[:200] + "..."
                    if len(contenido_completo) > 200
                    else contenido_completo
                )
                resultado["resumen_contenido"] = {
                    "idioma": primer_idioma,
                    "contenido_truncado": contenido_truncado,
                    "longitud_total": len(contenido_completo),
                }

        return resultado

    except Exception as e:
        return {
            "estado": "error",
            "mensaje": f"Error al obtener mensaje: {str(e)}",
            "library_id": library_id,
            "message_id": message_id,
            "timestamp": datetime.now().isoformat(),
        }
