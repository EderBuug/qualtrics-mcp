# 🔧 Configuración para Claude Desktop

## ❌ Error Detectado: "Server disconnected"

El error que viste ocurre porque la configuración necesita especificar el directorio de trabajo correctamente.

## ✅ Solución: Configuración Correcta

### Paso 1: Editar tu archivo .env

Primero, asegúrate de que tu archivo `.env` tenga las credenciales correctas:

```bash
QUALTRICS_API_TOKEN=tu_token_real_aqui
QUALTRICS_DATA_CENTER=ca1
QUALTRICS_BASE_URL=https://ca1.qualtrics.com
```

### Paso 2: Configurar Claude Desktop

**Ubicación del archivo de configuración:**
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`
- Mac: `~/Library/Application Support/Claude/claude_desktop_config.json`

**Configuración CORRECTA (con --directory):**

```json
{
  "mcpServers": {
    "qualtrics": {
      "command": "uv",
      "args": [
        "--directory",
        "C:/Gentera/MCP/qualtrics",
        "run",
        "python",
        "main.py"
      ],
      "env": {
        "QUALTRICS_API_TOKEN": "tu_token_real",
        "QUALTRICS_DATA_CENTER": "ca1"
      }
    }
  }
}
```

**⚠️ IMPORTANTE:**
1. Reemplaza `C:/Gentera/MCP/qualtrics` con la ruta completa a tu proyecto
2. Usa `/` (forward slashes) incluso en Windows
3. Reemplaza las credenciales con tus valores reales
4. O deja las credenciales vacías si usas el archivo `.env`

### Paso 3: Alternativa sin --directory

Si la opción anterior no funciona, prueba esta:

```json
{
  "mcpServers": {
    "qualtrics": {
      "command": "C:/Gentera/MCP/qualtrics/.venv/Scripts/python.exe",
      "args": [
        "C:/Gentera/MCP/qualtrics/main.py"
      ],
      "env": {
        "QUALTRICS_API_TOKEN": "tu_token_real",
        "QUALTRICS_DATA_CENTER": "ca1"
      }
    }
  }
}
```

### Paso 4: Verificar que uv esté en el PATH

Abre PowerShell y verifica:

```powershell
uv --version
```

Si no aparece, necesitas:
1. Localizar donde está instalado `uv`
2. Usar la ruta completa en la configuración

### Paso 5: Reiniciar Claude Desktop

1. **Cierra completamente** Claude Desktop (no solo minimizar)
2. **Abre el Task Manager** y asegúrate de que no quede ningún proceso de Claude
3. **Vuelve a abrir** Claude Desktop
4. Verifica el ícono de herramientas (🔧) en la interfaz

## 🔍 Diagnóstico de Problemas

### Error: "Server disconnected"

**Causas posibles:**
1. ❌ Ruta incorrecta al proyecto
2. ❌ `uv` no está en el PATH
3. ❌ Credenciales incorrectas
4. ❌ Dependencias no instaladas

**Soluciones:**

```bash
# 1. Verificar que uv funciona
uv --version

# 2. Instalar dependencias
cd C:\Gentera\MCP\qualtrics
uv sync

# 3. Probar el servidor manualmente
uv run python main.py
```

### Error: "Failed to start"

**Solución:** Usa rutas absolutas completas

```json
{
  "mcpServers": {
    "qualtrics": {
      "command": "C:/Users/TU_USUARIO/.cargo/bin/uv.exe",
      "args": [
        "--directory",
        "C:/Gentera/MCP/qualtrics",
        "run",
        "python",
        "main.py"
      ]
    }
  }
}
```

### Verificar Ubicación de UV

```powershell
# PowerShell
Get-Command uv | Select-Object -ExpandProperty Source

# CMD
where uv
```

## 🎯 Configuración Mínima (Solo .env)

Si ya configuraste las credenciales en `.env`, usa esta config simple:

```json
{
  "mcpServers": {
    "qualtrics": {
      "command": "uv",
      "args": [
        "--directory",
        "C:/Gentera/MCP/qualtrics",
        "run",
        "python",
        "main.py"
      ]
    }
  }
}
```

## ✅ Checklist de Verificación

Antes de reiniciar Claude Desktop:

- [ ] Archivo `.env` existe y tiene credenciales correctas
- [ ] Ejecutaste `uv sync` en el directorio del proyecto
- [ ] Probaste `uv run python main.py` manualmente y funciona
- [ ] La ruta en la config usa `/` (forward slashes)
- [ ] Las rutas son absolutas (completas)
- [ ] Guardaste el archivo de configuración JSON
- [ ] Cerraste COMPLETAMENTE Claude Desktop

## 🚀 Prueba Rápida

Antes de configurar Claude Desktop, prueba manualmente:

```bash
cd C:\Gentera\MCP\qualtrics
uv sync
uv run python main.py
```

Deberías ver:
```
🚀 Iniciando servidor MCP Qualtrics...
📡 Herramientas disponibles:
  1. configurar_credenciales
  ...
⏳ Esperando conexiones de clientes MCP...
```

Si esto funciona, entonces la configuración de Claude debería funcionar.

---

## 📝 Resumen de la Configuración Correcta

**Copia esto en `claude_desktop_config.json`:**

```json
{
  "mcpServers": {
    "qualtrics": {
      "command": "uv",
      "args": [
        "--directory",
        "C:/Gentera/MCP/qualtrics",
        "run",
        "python",
        "main.py"
      ],
      "env": {
        "QUALTRICS_API_TOKEN": "REEMPLAZA_CON_TU_TOKEN",
        "QUALTRICS_DATA_CENTER": "ca1"
      }
    }
  }
}
```

**Luego:**
1. Guarda el archivo
2. Cierra Claude Desktop completamente
3. Abre Claude Desktop
4. ¡Listo! 🎉

