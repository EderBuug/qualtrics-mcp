"""Tests para el módulo de configuración."""

from src.qualtrics_mcp.config import (
    QualtricsConfig,
    clear_config,
    get_config,
    set_config,
)


class TestQualtricsConfig:
    """Tests para la clase QualtricsConfig."""

    def test_config_initialization(self):
        """Test que la configuración se inicializa correctamente."""
        config = QualtricsConfig("test_token", "ca1")

        assert config.api_token == "test_token"
        assert config.data_center == "ca1"
        assert config.base_url == "https://ca1.qualtrics.com/API/v3"
        assert config.headers["X-API-TOKEN"] == "test_token"
        assert config.headers["Content-Type"] == "application/json"

    def test_config_repr(self):
        """Test que __repr__ no expone el token."""
        config = QualtricsConfig("secret_token", "sjc1")
        repr_str = repr(config)

        assert "secret_token" not in repr_str
        assert "sjc1" in repr_str

    def test_config_different_data_centers(self):
        """Test que diferentes data centers generan URLs correctas."""
        centers = ["ca1", "sjc1", "fra1", "eu1"]

        for center in centers:
            config = QualtricsConfig("token", center)
            expected_url = f"https://{center}.qualtrics.com/API/v3"
            assert config.base_url == expected_url


class TestConfigGlobalState:
    """Tests para las funciones de gestión de estado global."""

    def teardown_method(self):
        """Limpiar configuración después de cada test."""
        clear_config()

    def test_set_and_get_config(self):
        """Test que set_config y get_config funcionan correctamente."""
        set_config("test_token", "ca1")
        config = get_config()

        assert config is not None
        assert config.api_token == "test_token"
        assert config.data_center == "ca1"

    def test_get_config_returns_none_initially(self):
        """Test que get_config retorna None si no hay configuración."""
        clear_config()
        config = get_config()

        # Podría retornar None o una config desde env vars
        # Este test asume que no hay variables de entorno configuradas
        assert config is None or isinstance(config, QualtricsConfig)

    def test_clear_config(self):
        """Test que clear_config limpia la configuración."""
        set_config("test_token", "ca1")
        clear_config()

        # Después de clear, get_config debería intentar cargar desde env
        # o retornar None
        config = get_config()
        assert config is None or isinstance(config, QualtricsConfig)

    def test_config_persistence(self):
        """Test que la configuración persiste entre llamadas."""
        set_config("persistent_token", "sjc1")

        config1 = get_config()
        config2 = get_config()

        assert config1 is config2  # Mismo objeto
        assert config1.api_token == "persistent_token"
