"""Cliente HTTP para la API de Qualtrics con autenticación integrada."""

from typing import Any, cast

import httpx

from ..config import QualtricsConfig


class QualtricsClient:
    """Cliente HTTP para interactuar con la API de Qualtrics."""

    def __init__(self, config: QualtricsConfig):
        """
        Inicializa el cliente de Qualtrics.

        Args:
            config: Configuración de Qualtrics con credenciales
        """
        self.config = config
        self.client = httpx.Client(headers=config.headers, timeout=30.0)

    def __enter__(self) -> "QualtricsClient":
        """Context manager entry."""
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        """Context manager exit."""
        self.close()

    def close(self) -> None:
        """Cierra el cliente HTTP."""
        self.client.close()

    # ==================== Métodos de Autenticación ====================

    def test_connection(self) -> dict[str, Any]:
        """
        Prueba la conexión con la API de Qualtrics.

        Returns:
            Información del usuario autenticado
        """
        endpoint = f"{self.config.base_url}/whoami"
        response = self.client.get(endpoint)
        response.raise_for_status()
        return cast(dict[str, Any], response.json())

    # ==============================================================
    # ==================== Métodos de Librerías ====================
    # ==============================================================

    def get_libraries(self) -> list[dict[str, Any]]:
        """
        Obtiene todas las librerías disponibles.

        Returns:
            List[Dict[str, Any]]: Lista de librerías con paginación automática.
                Cada elemento contiene información de una librería.

        Example:
            >>> client = QualtricsClient(config)
            >>> libraries = client.get_libraries()
            >>> print(libraries[0])
            {
                "libraryId": "UR_6WCQkhThmaYjIYC",
                "libraryName": "Eder Vazquez"
            }
        """
        endpoint = f"{self.config.base_url}/libraries"
        libraries = []

        while True:
            response = self.client.get(endpoint)
            response.raise_for_status()
            data = response.json()

            libraries.extend(data["result"]["elements"])

            # Verificar paginación
            next_page = data["result"].get("nextPage")
            if not next_page:
                break

            endpoint = f"{self.config.base_url}/libraries?offset={next_page}"

        return libraries

    # ==============================================================
    # ==================== Métodos de Mensajes ====================
    # ==============================================================

    def get_library_messages(self, library_id: str) -> list[dict[str, Any]]:
        """
        Obtiene todos los mensajes de una librería específica.

        Args:
            library_id: ID de la librería

        Returns:
            Lista de mensajes con paginación automática

        Example:
            >>> client = QualtricsClient(config)
            >>> messages = client.get_library_messages("UR_6WCQkhThmaYjIYC")
            >>> print(messages[0])
            {
                "id": "MS_J2VlP47g4x08aaz",
                "description": "000_IEXC_2025",
                "category": "smsInvite"
            }
        """
        endpoint = f"{self.config.base_url}/libraries/{library_id}/messages"
        messages = []

        while True:
            response = self.client.get(endpoint)
            response.raise_for_status()
            data = response.json()

            messages.extend(data["result"]["elements"])

            # Verificar paginación
            next_page = data["result"].get("nextPage")
            if not next_page:
                break

            endpoint = f"{self.config.base_url}/libraries/{library_id}/messages?offset={next_page}"

        return messages

    def get_library_message(self, library_id: str, message_id: str) -> dict[str, Any]:
        """
        Obtiene información detallada de un mensaje específico.

        Args:
            library_id: ID de la librería
            message_id: ID del mensaje

        Returns:
            Dict[str, Any]: Información completa del mensaje incluyendo:
                - category: Categoría del mensaje (ej: "smsInvite")
                - description: Descripción/nombre del mensaje
                - messages: Diccionario con textos del mensaje por idioma

        Example:
            >>> client = QualtricsClient(config)
            >>> message = client.get_library_message(
            ...     "UR_6WCQkhThmaYjIYC",
            ...     "MS_J2VlP47g4x08aaz"
            ... )
            >>> print(message["description"])
            "000_IEXC_2025"
            >>> print(message["messages"]["es"])
            "Hola ${m://FirstName} ¿Como te tratamos en Compartamos?..."
        """
        endpoint = (
            f"{self.config.base_url}/libraries/{library_id}/messages/{message_id}"
        )

        headers = {"Accept": "application/json", "X-API-TOKEN": self.config.api_token}

        response = self.client.get(endpoint, headers=headers)
        response.raise_for_status()
        data = cast(dict[str, Any], response.json())

        return cast(dict[str, Any], data.get("result", {}))

    # ==============================================================
    # ==================== Métodos de Encuestas ====================
    # ==============================================================

    def get_surveys(self) -> list[dict[str, Any]]:
        """
        Obtiene todas las encuestas disponibles.

        Returns:
            List[Dict[str, Any]]: Lista de encuestas con paginación automática.
                Cada elemento contiene:
                - id: ID único de la encuesta
                - name: Nombre de la encuesta
                - ownerId: ID del propietario
                - lastModified: Fecha de última modificación (ISO 8601)
                - creationDate: Fecha de creación (ISO 8601)
                - isActive: Indica si la encuesta está activa

        Example:
            >>> client = QualtricsClient(config)
            >>> surveys = client.get_surveys()
            >>> print(f"Total de encuestas: {len(surveys)}")
            Total de encuestas: 46
            >>> print(surveys[0])
            {
                "id": "SV_0IYS2UJ2o2Uf0bk",
                "name": "VF Redispo Clientes_Venta cruzada crédito extra",
                "ownerId": "UR_3ZO27X7oMsaURcW",
                "lastModified": "2025-07-10T23:02:17Z",
                "creationDate": "2025-06-12T21:20:03Z",
                "isActive": false
            }
            >>> # Filtrar solo encuestas activas
            >>> active_surveys = [s for s in surveys if s['isActive']]
            >>> print(f"Encuestas activas: {len(active_surveys)}")

        """
        endpoint = f"{self.config.base_url}/surveys"
        surveys = []

        while True:
            response = self.client.get(endpoint)
            response.raise_for_status()
            data = response.json()

            surveys.extend(data["result"]["elements"])

            # Verificar paginación
            next_page = data["result"].get("nextPage")
            if not next_page:
                break

            endpoint = f"{self.config.base_url}/surveys?offset={next_page}"

        return surveys

    # ==============================================================
    # ==================== Métodos de Distribuciones SMS ====================
    # ==============================================================

    def get_sms_distributions(
        self, survey_id: str, last_distr: int = 50
    ) -> list[dict[str, Any]]:
        """
        Obtiene las distribuciones SMS para una encuesta específica.

        Args:
            survey_id (str): ID de la encuesta (obligatorio)
            last_distr (int, optional): Número de distribuciones a recuperar.
                La API devuelve las últimas N distribuciones según este valor.
                Por defecto: 50

        Returns:
        List[Dict[str, Any]]: Lista de distribuciones SMS con paginación automática.
            Cada elemento contiene:
            - id: ID único de la distribución
            - ownerId: ID del propietario
            - organizationId: ID de la organización
            - requestStatus: Estado de la distribución (ej: "Finished")
            - requestType: Tipo de solicitud (ej: "Invite")
            - surveyId: ID de la encuesta asociada
            - name: Nombre de la distribución
            - sendDate: Fecha de envío (ISO 8601)
            - recipients: Diccionario con información de destinatarios
            - message: Diccionario con información del mensaje
            - stats: Diccionario de Estadísticas (sent, failed, started, finished, credits, segments)

        Example:
            >>> client = QualtricsClient(config)
            >>> # Obtener las últimas 50 distribuciones (por defecto)
            >>> distributions = client.get_sms_distributions("SV_4PDXy2P957EfFRk")
            >>> print(f"Total: {len(distributions)}")
            Total: 50

            >>> # Obtener las últimas 10 distribuciones
            >>> distributions = client.get_sms_distributions("SV_4PDXy2P957EfFRk", last_distr=10)
            >>> print(distributions[0]["name"])
            "00_IEXC 2025 Oct 18 14:00"

            >>> # Acceder a las estadísticas
            >>> print(f"Enviados: {distributions[0]['stats']['sent']}")
            Enviados: 14980
            >>> print(f"Completados: {distributions[0]['stats']['finished']}")
            Completados: 233

            >>> # Filtrar distribuciones completadas
            >>> finished = [d for d in distributions if d['requestStatus'] == 'Finished']

        """

        endpoint = f"{self.config.base_url}/distributions/sms"
        distributions = []

        params: dict[str, Any] = {"surveyId": survey_id, "pageSize": last_distr}

        while True:
            response = self.client.get(endpoint, params=params)
            response.raise_for_status()
            data = response.json()

            elements = data["result"]["elements"]
            distributions.extend(elements)

            # Verificar paginación
            next_page = data["result"].get("nextPage")
            if not next_page:
                break

            # Manejar skipToken para siguiente página
            if isinstance(next_page, str):
                if "skipToken=" in next_page:
                    # Extraer skipToken de la URL
                    from urllib.parse import parse_qs, urlparse

                    parsed_url = urlparse(next_page)
                    query_dict = parse_qs(parsed_url.query)
                    skip_token_value = query_dict.get("skipToken", [None])[0]

                    if skip_token_value:
                        params["skipToken"] = skip_token_value
                    else:
                        break
                else:
                    params["skipToken"] = next_page
            else:
                break

        return distributions
