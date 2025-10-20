"""Herramientas MCP para gestión de encuestas."""

from datetime import datetime
from typing import Any

from ..api.client import QualtricsClient
from ..config import get_config


def listar_encuestas() -> dict[str, Any]:
    """
    Obtiene la lista completa de encuestas disponibles en Qualtrics.

    Esta herramienta consulta la API de Qualtrics para obtener todas las encuestas
    accesibles, incluyendo información como ID, nombre, propietario, fecha de
    modificación y estado activo.

    Returns:
        Dict con información de todas las encuestas y estadísticas
    """
    try:
        config = get_config()

        if not config:
            return {
                "estado": "no_configurado",
                "mensaje": "Credenciales no configuradas",
                "timestamp": datetime.now().isoformat(),
            }

        with QualtricsClient(config) as client:
            surveys = client.get_surveys()

        # Procesar y formatear los datos
        surveys_formatted = []
        encuestas_activas = 0
        encuestas_inactivas = 0
        propietarios = set()

        for survey in surveys:
            # Extraer y formatear información
            survey_data = {
                "survey_id": survey.get("id", ""),
                "nombre": survey.get("name", ""),
                "propietario": survey.get("ownerId", ""),
                "ultima_modificacion": survey.get("lastModified", ""),
                "activa": survey.get("isActive", False),
            }

            # Información adicional
            if survey.get("creationDate"):
                survey_data["fecha_creacion"] = survey.get("creationDate")

            if survey.get("brandId"):
                survey_data["brand_id"] = survey.get("brandId")

            if survey.get("surveyStatus"):
                survey_data["estado_encuesta"] = survey.get("surveyStatus")

            # Contadores
            if survey_data["activa"]:
                encuestas_activas += 1
            else:
                encuestas_inactivas += 1

            # Propietarios únicos
            if survey_data["propietario"]:
                propietarios.add(survey_data["propietario"])

            surveys_formatted.append(survey_data)

        # Ordenar por fecha de última modificación (más recientes primero)
        surveys_formatted.sort(
            key=lambda x: x.get("ultima_modificacion", ""), reverse=True
        )

        # Estadísticas
        estadisticas = {
            "total_encuestas": len(surveys_formatted),
            "encuestas_activas": encuestas_activas,
            "encuestas_inactivas": encuestas_inactivas,
            "propietarios_unicos": sorted(propietarios),
            "total_propietarios": len(propietarios),
        }

        # Las 5 más recientes
        encuestas_recientes = (
            surveys_formatted[:5] if len(surveys_formatted) > 0 else []
        )

        resultado = {
            "estado": "exito",
            **estadisticas,
            "encuestas": surveys_formatted,
            "encuestas_recientes": encuestas_recientes,
            "timestamp": datetime.now().isoformat(),
        }

        return resultado

    except Exception as e:
        return {
            "estado": "error",
            "mensaje": f"Error al listar encuestas: {str(e)}",
            "timestamp": datetime.now().isoformat(),
        }
