# 🚀 Prueba Rápida del Servidor MCP Qualtrics

## ⚡ Método Más Rápido (Recomendado)

### Windows:
```bash
.\test_servidor.bat
```

### Linux/Mac:
```bash
chmod +x test_servidor.sh
./test_servidor.sh
```

## 📝 O Hazlo Manualmente

### 1. Configura tus credenciales

Edita el archivo `.env`:
```bash
QUALTRICS_API_TOKEN=tu_token_real
QUALTRICS_DATA_CENTER=ca1
```

### 2. Ejecuta con MCP Inspector

```bash
npx @modelcontextprotocol/inspector uv run python main.py
```

### 3. Abre en tu navegador

El Inspector te dará una URL como: **http://localhost:5173**

## 🎯 Herramientas Disponibles en el Inspector

Una vez abierto el Inspector, verás 6 herramientas:

### ✅ 1. configurar_credenciales
Configura credenciales dinámicamente (útil si no usas `.env`)

### 📚 2. obtener_librerias  
Lista todas las librerías de Qualtrics

### 💬 3. obtener_mensajes_libreria
Lista mensajes de una librería específica

### 🔍 4. obtener_detalle_mensaje
Obtiene el detalle completo de un mensaje (con variables Qualtrics)

### 📊 5. obtener_encuestas
Lista todas las encuestas con estadísticas

### 📱 6. obtener_distribuciones_sms
Lista distribuciones SMS de una encuesta

## 🔄 Flujo de Prueba Sugerido

```
1. obtener_librerias → Copiar un library_id
2. obtener_mensajes_libreria → Copiar un message_id  
3. obtener_detalle_mensaje → Ver el mensaje completo
4. obtener_encuestas → Copiar un survey_id
5. obtener_distribuciones_sms → Ver distribuciones
```

## 📂 Archivos Creados para Ti

- ✅ `COMO_USAR_INSPECTOR.md` - Guía detallada
- ✅ `test_servidor.bat` - Script para Windows
- ✅ `test_servidor.sh` - Script para Linux/Mac
- ✅ `ESTRUCTURA_MIGRADA.md` - Documentación de la estructura
- ✅ `.env` - Archivo de configuración (edítalo con tus credenciales)

## ❓ Si algo no funciona

1. **Error de credenciales:** Edita `.env` o usa `configurar_credenciales`
2. **Error de módulos:** Ejecuta `uv sync`
3. **Más ayuda:** Lee `COMO_USAR_INSPECTOR.md`

---

**¡Listo! Ahora ejecuta el script y prueba tu servidor MCP de Qualtrics! 🎉**

