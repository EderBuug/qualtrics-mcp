# Changelog

Todos los cambios notables en este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [0.1.0] - 2025-10-20

### Añadido
- Servidor MCP inicial para integración con Qualtrics API
- 6 herramientas MCP:
  1. `configurar_credenciales` - Configuración de API token y data center
  2. `obtener_librerias` - Listar librerías disponibles
  3. `obtener_mensajes_libreria` - Listar mensajes de una librería
  4. `obtener_detalle_mensaje` - Obtener detalles de mensaje específico
  5. `obtener_encuestas` - Listar encuestas con estadísticas
  6. `obtener_distribuciones_sms` - Listar distribuciones SMS por encuesta
- Cliente HTTP asíncrono para API de Qualtrics
- Manejo automático de paginación
- Validación robusta de parámetros
- Configuración flexible vía variables de entorno
- Documentación completa
- Scripts de instalación y prueba

### Características Técnicas
- Soporte para Python 3.13+
- Uso de FastMCP para servidor MCP
- Type hints completos
- Manejo robusto de errores
- Logging estructurado

