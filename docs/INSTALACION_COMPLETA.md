# 📦 Instalación Completa - MCP Qualtrics

## ⚠️ Problema Detectado: No tienes Node.js/npx

Para usar el **MCP Inspector** necesitas tener Node.js instalado.

## 🔧 Opciones de Solución

### Opción 1: Instalar Node.js (Recomendado para Testing)

1. **Descargar Node.js**
   - Ve a: https://nodejs.org
   - Descarga la versión LTS (Long Term Support)
   - Instala con las opciones por defecto

2. **Verificar instalación**
   ```bash
   node --version
   npm --version
   npx --version
   ```

3. **Ejecutar con Inspector**
   ```bash
   npx @modelcontextprotocol/inspector uv run python main.py
   ```

### Opción 2: Usar Claude Desktop Directamente (Sin Inspector)

Si ya tienes Claude Desktop, puedes configurar el servidor directamente:

#### 1. Ubicar el archivo de configuración

**Windows:**
```
%APPDATA%\Claude\claude_desktop_config.json
```

**Mac:**
```
~/Library/Application Support/Claude/claude_desktop_config.json
```

#### 2. Editar la configuración

Agrega esto al archivo JSON:

```json
{
  "mcpServers": {
    "qualtrics": {
      "command": "uv",
      "args": [
        "run",
        "python",
        "C:/Gentera/MCP/qualtrics/main.py"
      ],
      "env": {
        "QUALTRICS_API_TOKEN": "tu_token_aqui",
        "QUALTRICS_DATA_CENTER": "ca1"
      }
    }
  }
}
```

**⚠️ Importante:** 
- Reemplaza `C:/Gentera/MCP/qualtrics/main.py` con la ruta completa a tu `main.py`
- Usa `/` (forward slashes) incluso en Windows
- Reemplaza las credenciales con tus valores reales

#### 3. Reiniciar Claude Desktop

Cierra completamente Claude Desktop y vuélvelo a abrir.

#### 4. Verificar que funciona

En Claude Desktop, deberías ver el ícono de herramientas (🔧) y poder acceder a las 6 herramientas de Qualtrics.

### Opción 3: Ejecutar Servidor Solo (Sin UI)

Si solo quieres verificar que el servidor funciona:

```bash
# Ejecutar directamente
uv run python main.py

# O usar el script
.\ejecutar_servidor.bat
```

**Nota:** El servidor correrá en modo stdio y esperará conexiones de clientes MCP.

## 🎯 Configuración de Credenciales

### Método 1: Archivo .env (Recomendado)

Edita el archivo `.env` en la raíz del proyecto:

```bash
QUALTRICS_API_TOKEN=tu_token_real
QUALTRICS_DATA_CENTER=ca1
QUALTRICS_BASE_URL=https://ca1.qualtrics.com
```

### Método 2: Variables de Entorno del Sistema

**Windows (PowerShell):**
```powershell
$env:QUALTRICS_API_TOKEN="tu_token"
$env:QUALTRICS_DATA_CENTER="ca1"
```

**Windows (CMD):**
```cmd
set QUALTRICS_API_TOKEN=tu_token
set QUALTRICS_DATA_CENTER=ca1
```

### Método 3: Configuración Dinámica

Usa la herramienta `configurar_credenciales` del MCP (solo funciona cuando el servidor está conectado a un cliente).

## 📍 Obtener tus Credenciales de Qualtrics

1. **Inicia sesión en Qualtrics**
   - Ve a tu cuenta de Qualtrics

2. **Generar Token de API**
   - Account Settings → Qualtrics IDs
   - API → Generate Token
   - Copia el token generado

3. **Identificar tu Data Center**
   - Mira la URL de Qualtrics cuando estás logueado
   - Ejemplo: `https://ca1.qualtrics.com` → Data Center: `ca1`
   - Ejemplo: `https://sjc1.qualtrics.com` → Data Center: `sjc1`

## 🔍 Verificar que Todo Funciona

### 1. Verificar Imports
```bash
uv run python -c "from src.qualtrics_mcp.server import main; print('✅ OK')"
```

### 2. Verificar Dependencias
```bash
uv sync
uv pip list | findstr "fastmcp httpx pydantic"
```

### 3. Ejecutar Servidor
```bash
# Con Inspector (requiere Node.js)
npx @modelcontextprotocol/inspector uv run python main.py

# Sin Inspector (solo para verificar que inicia)
uv run python main.py
```

## ❓ Solución de Problemas

### Error: "npx no se reconoce"
- **Solución:** Instala Node.js desde https://nodejs.org
- **Alternativa:** Usa Claude Desktop directamente

### Error: "Credenciales no configuradas"
- **Solución:** Edita el archivo `.env` o usa `configurar_credenciales`

### Error: "ModuleNotFoundError"
- **Solución:** Ejecuta `uv sync` para instalar dependencias

### Error: "API Error 401"
- **Solución:** Verifica que tu token de API sea correcto
- **Solución:** Verifica que el data center sea correcto

## 📚 Recursos Adicionales

- **MCP Inspector:** https://github.com/modelcontextprotocol/inspector
- **FastMCP Docs:** https://github.com/jlowin/fastmcp
- **Qualtrics API Docs:** https://api.qualtrics.com/

---

## 🚀 Resumen de Comandos Rápidos

```bash
# Instalar dependencias
uv sync

# Ejecutar con Inspector (requiere Node.js)
npx @modelcontextprotocol/inspector uv run python main.py

# Ejecutar sin Inspector
uv run python main.py

# Ejecutar con script
.\ejecutar_servidor.bat
```

---

**¿Qué opción prefieres?**
1. Instalar Node.js para usar el Inspector (mejor para desarrollo)
2. Configurar en Claude Desktop directamente (mejor para uso final)
3. Solo verificar que funciona (sin UI)

