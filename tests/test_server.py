"""Tests para el módulo del servidor MCP."""

from src.qualtrics_mcp.config import QualtricsConfig
from src.qualtrics_mcp.server import mcp


class TestServidor:
    """Tests para el servidor MCP."""

    def test_mcp_server_creado(self):
        """Test que el servidor MCP se crea correctamente."""
        assert mcp is not None
        assert mcp.name == "qualtrics-mcp"

    def test_mcp_es_fastmcp(self):
        """Test que el servidor es una instancia de FastMCP."""
        from fastmcp import FastMCP

        assert isinstance(mcp, FastMCP)


class TestConfiguracion:
    """Tests para funcionalidad de configuración."""

    def test_qualtrics_config_creation(self):
        """Test creación de configuración de Qualtrics."""
        config = QualtricsConfig("test_token", "ca1")

        assert config.api_token == "test_token"
        assert config.data_center == "ca1"
        assert config.base_url == "https://ca1.qualtrics.com/API/v3"
        assert config.headers["X-API-TOKEN"] == "test_token"


# Nota: Para tests más completos de las herramientas, se recomienda:
# - Tests de integración con API real (marcados como @pytest.mark.integration)
# - Fixtures para datos de prueba consistentes
# - Mocks de las llamadas HTTP para pruebas unitarias de tools/
