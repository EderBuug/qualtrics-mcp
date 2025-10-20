# 🔍 Cómo Usar MCP Inspector con tu Servidor Qualtrics

## 📋 Pasos para Probar el Servidor

### 1. Instalar MCP Inspector (si no lo tienes)

```bash
# Usando npx (recomendado - no requiere instalación)
npx @modelcontextprotocol/inspector

# O instalar globalmente
npm install -g @modelcontextprotocol/inspector
```

### 2. Configurar tus Credenciales de Qualtrics

Edita el archivo `.env` en la raíz del proyecto:

```bash
# Archivo .env
QUALTRICS_API_TOKEN=tu_token_real_aqui
QUALTRICS_DATA_CENTER=ca1
QUALTRICS_BASE_URL=https://ca1.qualtrics.com
```

**📝 Nota:** Reemplaza `tu_token_real_aqui` y `ca1` con tus credenciales reales.

### 3. Ejecutar el Servidor con MCP Inspector

Tienes **dos opciones**:

#### **Opción A: Usando npx (Recomendado)**

```bash
npx @modelcontextprotocol/inspector uv run python main.py
```

#### **Opción B: Usando instalación global**

```bash
mcp-inspector uv run python main.py
```

### 4. Abrir el Inspector en tu Navegador

1. El Inspector te dará una URL, algo como: `http://localhost:5173`
2. Ábrela en tu navegador
3. Verás la interfaz del Inspector

## 🎯 Probar las Herramientas

Una vez en el Inspector, verás **6 herramientas disponibles**:

### 1️⃣ **configurar_credenciales**
```json
{
  "api_token": "tu_token_aqui",
  "data_center": "ca1"
}
```
**Nota:** Úsala primero si no tienes credenciales en `.env`

### 2️⃣ **obtener_librerias**
```json
{}
```
Sin parámetros. Lista todas las librerías.

### 3️⃣ **obtener_mensajes_libreria**
```json
{
  "library_id": "UR_xxxxxxxxxx"
}
```
Reemplaza con un ID real de librería.

### 4️⃣ **obtener_detalle_mensaje**
```json
{
  "library_id": "UR_xxxxxxxxxx",
  "message_id": "MS_xxxxxxxxxx"
}
```

### 5️⃣ **obtener_encuestas**
```json
{}
```
Sin parámetros. Lista todas las encuestas.

### 6️⃣ **obtener_distribuciones_sms**
```json
{
  "survey_id": "SV_xxxxxxxxxx"
}
```
Formato: `SV_` seguido de 11-15 caracteres alfanuméricos.

## 🔄 Flujo de Prueba Recomendado

```bash
# 1. Ejecutar el servidor con Inspector
npx @modelcontextprotocol/inspector uv run python main.py

# 2. En el navegador (http://localhost:5173):
#    - Paso 1: configurar_credenciales (si es necesario)
#    - Paso 2: obtener_librerias (para obtener library_id)
#    - Paso 3: obtener_mensajes_libreria (con library_id)
#    - Paso 4: obtener_encuestas (para obtener survey_id)
#    - Paso 5: obtener_distribuciones_sms (con survey_id)
```

## 🐛 Solución de Problemas

### Error: "Credenciales no configuradas"

**Solución:**
1. Verifica que el archivo `.env` existe y tiene las credenciales correctas
2. O usa la herramienta `configurar_credenciales` en el Inspector

### Error: "ModuleNotFoundError"

**Solución:**
```bash
# Reinstalar dependencias
uv sync
```

### Error al conectar con Qualtrics API

**Solución:**
1. Verifica tu token de API
2. Verifica el data center (ca1, sjc1, fra1, etc.)
3. Revisa que tu token tenga los permisos necesarios

### El servidor no inicia

**Solución:**
```bash
# Probar imports
uv run python -c "from src.qualtrics_mcp.server import main; print('OK')"

# Ver errores detallados
uv run python main.py
```

## 📊 Qué Esperar

### Respuesta Exitosa
```json
{
  "estado": "exito",
  "total_librerias": 5,
  "librerias": [...],
  "timestamp": "2024-..."
}
```

### Respuesta de Error
```json
{
  "estado": "error",
  "mensaje": "Descripción del error",
  "timestamp": "2024-..."
}
```

## 🎨 Comandos Útiles

```bash
# Ver estructura del proyecto
tree /F src

# Listar archivos Python
Get-ChildItem -Recurse -Filter *.py

# Ver dependencias instaladas
uv pip list

# Ejecutar sin Inspector (solo para debug)
uv run python main.py
```

## 📝 Notas Importantes

1. **El servidor corre en modo stdio** - No tiene puerto HTTP
2. **El Inspector actúa como proxy** - Permite interactuar visualmente
3. **Las credenciales en `.env` son opcionales** - Puedes configurarlas dinámicamente
4. **Todas las respuestas son en JSON** - Formato estructurado

## 🚀 Siguiente Paso

Una vez probado en Inspector, puedes configurarlo en **Claude Desktop** u otro cliente MCP:

```json
// En claude_desktop_config.json
{
  "mcpServers": {
    "qualtrics": {
      "command": "uv",
      "args": ["run", "python", "C:/Gentera/MCP/qualtrics/main.py"],
      "env": {
        "QUALTRICS_API_TOKEN": "tu_token",
        "QUALTRICS_DATA_CENTER": "ca1"
      }
    }
  }
}
```

---

**¿Listo para probar? Ejecuta:**
```bash
npx @modelcontextprotocol/inspector uv run python main.py
```
