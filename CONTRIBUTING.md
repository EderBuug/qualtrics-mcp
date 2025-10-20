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
git clone https://github.com/tu-usuario/qualtrics-mcp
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

### Ejemplo de código:
```python
def obtener_libreria(library_id: str) -> Dict[str, Any]:
    """
    Obtiene información de una librería específica.
    
    Args:
        library_id: ID único de la librería en Qualtrics
        
    Returns:
        Diccionario con información de la librería
        
    Raises:
        ValueError: Si library_id no es válido
        APIError: Si la API retorna un error
    """
    if not library_id:
        raise ValueError("library_id es requerido")
    
    # Implementation...
    return result
```

### Commits
Formato de mensajes de commit:
```
tipo: descripción corta (máx 50 caracteres)

Descripción más detallada si es necesaria (máx 72 caracteres por línea)

- Punto adicional 1
- Punto adicional 2
```

Tipos de commit:
- `feat`: Nueva funcionalidad
- `fix`: Corrección de bug
- `docs`: Cambios en documentación
- `style`: Formateo, punto y coma faltantes, etc.
- `refactor`: Refactorización de código
- `test`: Agregar o modificar tests
- `chore`: Tareas de mantenimiento

### Tests
- Usa `pytest` para tests
- Organiza tests en `tests/`
- Nombra archivos como `test_*.py`
- Busca cobertura > 80%

## Estructura del Proyecto

```
qualtrics-mcp/
├── src/qualtrics_mcp/     # Código fuente
│   ├── api/               # Cliente API
│   ├── tools/             # Herramientas MCP
│   ├── config.py          # Configuración
│   └── server.py          # Servidor principal
├── tests/                 # Tests
└── docs/                  # Documentación
```

## Agregar una Nueva Herramienta MCP

1. Crea la función en `src/qualtrics_mcp/tools/`
2. Importa y decora en `src/qualtrics_mcp/server.py`:
```python
@mcp.tool()
def mi_nueva_herramienta(param: str) -> Dict[str, Any]:
    """Descripción de la herramienta."""
    return implementacion_herramienta(param)
```
3. Agrega tests en `tests/`
4. Actualiza documentación

## Preguntas?

Si tienes preguntas, no dudes en:
- Abrir un issue
- Contactar a los mantenedores
- Revisar la documentación existente

---

¡Gracias por contribuir! 🙏

