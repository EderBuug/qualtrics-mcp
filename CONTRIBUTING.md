# Contribuyendo a Qualtrics MCP

¡Gracias por tu interés en contribuir a Qualtrics MCP! 🎉

## 📋 Tabla de Contenidos

- [Código de Conducta](#código-de-conducta)
- [¿Cómo puedo contribuir?](#cómo-puedo-contribuir)
- [Configuración del Entorno de Desarrollo](#configuración-del-entorno-de-desarrollo)
- [Proceso de Contribución](#proceso-de-contribución)
- [Guía de Estilo](#guía-de-estilo)
- [Reportar Bugs](#reportar-bugs)
- [Sugerir Mejoras](#sugerir-mejoras)

## Código de Conducta

Este proyecto y todos los que participan en él se rigen por nuestro compromiso de mantener un ambiente abierto y acogedor. Al participar, se espera que mantengas este ambiente.

## ¿Cómo puedo contribuir?

### Reportar Bugs

Si encuentras un bug, por favor crea un issue incluyendo:
- Una descripción clara del problema
- Pasos para reproducir el bug
- Comportamiento esperado vs comportamiento actual
- Tu entorno (OS, versión de Python, etc.)
- Logs relevantes

### Sugerir Mejoras

Las sugerencias de mejoras son bienvenidas. Por favor:
- Usa un título claro y descriptivo
- Proporciona una descripción detallada de la mejora sugerida
- Explica por qué esta mejora sería útil

### Pull Requests

1. Haz fork del repositorio
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Haz commit de tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Configuración del Entorno de Desarrollo

```bash
# Clonar el repositorio
git clone https://github.com/EderBuug/qualtrics-mcp
cd qualtrics-mcp

# Instalar dependencias de desarrollo
uv sync --dev

# Configurar variables de entorno
cp env.example .env
# Editar .env con tus credenciales

# Ejecutar tests
uv run pytest

# Ejecutar linting
uv run ruff check src/ tests/

# Ejecutar formateo
uv run ruff format src/ tests/

# Type checking
uv run mypy src/
```

## Proceso de Contribución

1. **Issue First**: Para cambios grandes, crea primero un issue para discutir
2. **Tests**: Asegúrate de que todos los tests pasen
3. **Cobertura**: Agrega tests para nuevo código
4. **Documentación**: Actualiza la documentación si es necesario
5. **Linting**: El código debe pasar `ruff check`
6. **Type Hints**: Usa type hints en todo el código nuevo
7. **Commits**: Mensajes de commit claros y descriptivos

## Guía de Estilo

### Python
- Seguimos PEP 8
- Usamos `ruff` para linting y formateo
- Type hints son obligatorios
- Docstrings en formato Google/NumPy

### Tests
- Usa `pytest` para tests
- Organiza tests en `tests/`
- Nombra archivos como `test_*.py`
- Busca cobertura > 80%

## Preguntas?

Si tienes preguntas, no dudes en:
- Abrir un issue
- Contactar a los mantenedores
- Revisar la documentación existente

---

¡Gracias por contribuir! 🙏
