"""Herramientas MCP para gestión de distribuciones SMS."""

import re
from datetime import datetime
from typing import Any

from ..api.client import QualtricsClient
from ..config import get_config


def listar_distribuciones_sms(survey_id: str) -> dict[str, Any]:
    """
    Obtiene la lista de todas las distribuciones SMS para una encuesta específica.

    Args:
        survey_id: ID de la encuesta (OBLIGATORIO) - formato: SV_[a-zA-Z0-9]{11,15}

    Returns:
        Dict con información completa de las distribuciones SMS
    """
    try:
        config = get_config()

        if not config:
            return {
                "estado": "no_configurado",
                "mensaje": "Credenciales no configuradas",
                "survey_id": survey_id,
                "timestamp": datetime.now().isoformat(),
            }

        # Validar survey_id obligatorio
        if not survey_id:
            return {
                "estado": "error",
                "mensaje": "survey_id es obligatorio para obtener distribuciones SMS",
                "survey_id": survey_id,
                "timestamp": datetime.now().isoformat(),
            }

        # Validar formato del survey_id
        if not re.match(r"^SV_[a-zA-Z0-9]{11,15}$", survey_id):
            return {
                "estado": "error",
                "mensaje": f"survey_id debe tener el formato SV_[a-zA-Z0-9]{{11,15}}. Recibido: {survey_id}",
                "survey_id": survey_id,
                "timestamp": datetime.now().isoformat(),
            }

        with QualtricsClient(config) as client:
            distributions = client.get_sms_distributions(survey_id)

        # Procesar y formatear los datos
        distributions_formatted = []
        estadisticas_globales: dict[str, int | float] = {
            "total_enviados": 0,
            "total_fallidos": 0,
            "total_iniciados": 0,
            "total_completados": 0,
            "creditos_totales": 0,
            "segmentos_totales": 0,
        }

        estados_solicitud: dict[str, int] = {}
        tipos_solicitud: dict[str, int] = {}
        propietarios_unicos = set()

        for dist in distributions:
            # Información básica
            distribution_data = {
                "distribution_id": dist.get("id", ""),
                "nombre": dist.get("name", ""),
                "propietario": dist.get("ownerId", ""),
                "organizacion": dist.get("organizationId", ""),
                "estado_solicitud": dist.get("requestStatus", ""),
                "tipo_solicitud": dist.get("requestType", ""),
                "fecha_envio": dist.get("sendDate", ""),
                "encuesta_id": dist.get("surveyId", ""),
            }

            # Información de destinatarios
            recipients = dist.get("recipients", {})
            if recipients:
                distribution_data["destinatarios"] = {
                    "lista_correo_id": recipients.get("mailingListId", ""),
                    "contacto_id": recipients.get("contactId", ""),
                    "biblioteca_id": recipients.get("libraryId", ""),
                    "muestra_id": recipients.get("sampleId", ""),
                    "transaccion_id": recipients.get("transactionId", ""),
                    "lote_transaccion_id": recipients.get("transactionBatchId", ""),
                }

            # Información del mensaje
            message = dist.get("message", {})
            if message:
                distribution_data["mensaje"] = {
                    "biblioteca_id": message.get("libraryId", ""),
                    "mensaje_id": message.get("messageId", ""),
                    "tipo_mensaje": message.get("messageType", ""),
                }

            # Estadísticas
            stats = dist.get("stats", {})
            if stats:
                estadisticas = {
                    "enviados": stats.get("sent", 0),
                    "fallidos": stats.get("failed", 0),
                    "iniciados": stats.get("started", 0),
                    "completados": stats.get("finished", 0),
                    "creditos_usados": stats.get("credits", 0),
                    "segmentos": stats.get("segments", 0),
                }
                distribution_data["estadisticas"] = estadisticas

                # Acumular estadísticas globales
                estadisticas_globales["total_enviados"] += estadisticas["enviados"]
                estadisticas_globales["total_fallidos"] += estadisticas["fallidos"]
                estadisticas_globales["total_iniciados"] += estadisticas["iniciados"]
                estadisticas_globales["total_completados"] += estadisticas[
                    "completados"
                ]
                estadisticas_globales["creditos_totales"] += estadisticas[
                    "creditos_usados"
                ]
                estadisticas_globales["segmentos_totales"] += estadisticas["segmentos"]

            # Recopilar datos para análisis
            estado = distribution_data["estado_solicitud"]
            if estado:
                estados_solicitud[estado] = estados_solicitud.get(estado, 0) + 1

            tipo = distribution_data["tipo_solicitud"]
            if tipo:
                tipos_solicitud[tipo] = tipos_solicitud.get(tipo, 0) + 1

            if distribution_data["propietario"]:
                propietarios_unicos.add(distribution_data["propietario"])

            distributions_formatted.append(distribution_data)

        # Ordenar por fecha de envío (más recientes primero)
        distributions_formatted.sort(
            key=lambda x: x.get("fecha_envio", ""), reverse=True
        )

        # Calcular tasa de éxito global
        if estadisticas_globales["total_enviados"] > 0:
            tasa_exito = (
                (
                    estadisticas_globales["total_enviados"]
                    - estadisticas_globales["total_fallidos"]
                )
                / estadisticas_globales["total_enviados"]
            ) * 100
            estadisticas_globales["tasa_exito_porcentaje"] = float(round(tasa_exito, 2))
        else:
            estadisticas_globales["tasa_exito_porcentaje"] = float(0)

        # Análisis
        analisis = {
            "estados_solicitud": estados_solicitud,
            "tipos_solicitud": tipos_solicitud,
            "propietarios_unicos": sorted(propietarios_unicos),
            "total_propietarios": len(propietarios_unicos),
        }

        resultado = {
            "estado": "exito",
            "survey_id": survey_id,
            "total_distribuciones": len(distributions_formatted),
            "estadisticas_globales": estadisticas_globales,
            "analisis": analisis,
            "distribuciones": distributions_formatted,
            "timestamp": datetime.now().isoformat(),
        }

        return resultado

    except Exception as e:
        return {
            "estado": "error",
            "mensaje": f"Error al listar distribuciones SMS: {str(e)}",
            "survey_id": survey_id,
            "timestamp": datetime.now().isoformat(),
        }
