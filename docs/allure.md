# Reportes con Allure: guía paso a paso

Allure tiene dos piezas:
1. **`allure-pytest`** (librería Python): durante la ejecución escribe resultados crudos en JSON en `reports/allure-results/`.
2. **Allure CLI** (herramienta aparte, requiere Java): convierte esos JSON en un reporte HTML.

> En este proyecto la integración ya está hecha en el código (pasos 2 a 5). Si partes de cero, sigue todos los pasos.

## Paso 1. Instalar Java (requisito del CLI)
Allure 2 necesita Java 8 o superior.
```bash
java -version          # si responde con una versión, ya lo tienes
```
- **Windows:** instala [Eclipse Temurin JDK 17](https://adoptium.net/) y marca la opción *Set JAVA_HOME*.
- **macOS:** `brew install openjdk@17`
- **Linux (Debian/Ubuntu):** `sudo apt install openjdk-17-jre`

## Paso 2. Instalar el adaptador de Pytest
Ya está en `requirements.txt`:
```bash
pip install -r requirements.txt      # incluye allure-pytest
```

## Paso 3. Instalar Allure CLI (elige una opción)
| Sistema | Comando |
|---------|---------|
| Windows (Scoop) | `scoop install allure` |
| macOS (Homebrew) | `brew install allure` |
| Cualquiera con Node.js | `npm install -g allure-commandline` |

Verifica: `allure --version` (debe mostrar 2.x).

## Paso 4. Configurar Pytest para generar resultados
En `pytest.ini` (ya configurado):
```ini
addopts = -ra --strict-markers --alluredir=reports/allure-results --clean-alluredir
```
- `--alluredir`: carpeta donde se guardan los resultados crudos.
- `--clean-alluredir`: borra los resultados de la corrida anterior para que el reporte no mezcle ejecuciones.

`reports/` está en `.gitignore`: los reportes no se suben al repo.

## Paso 5. Qué agrega el framework al reporte (ya implementado)
- **Request y Response de cada llamada** (`api/base_client.py` + `utils/allure_helpers.py`): cada request aparece como un *step* `POST auth/login`, con dos adjuntos JSON (request y response).
  Los datos sensibles (`Authorization`, `token`, `userPassword`, `password`) se muestran como `***`.
- **Organización por Epic / Feature**: cada módulo de tests declara, por ejemplo,
  `pytestmark = [pytest.mark.auth, allure.epic("API E-commerce"), allure.feature("Autenticación")]`.
- **Severidad**: los tests `smoke` llevan `@allure.severity(allure.severity_level.CRITICAL)`.
- **Títulos legibles**: ejemplo `@allure.title("AUTH-01 Login exitoso devuelve token y userId")`.
- **Ambiente**: `conftest.py` escribe `environment.properties` (Base URL, Python, Playwright, SO) al terminar la sesión; se ve en el widget *Environment*.
- Los markers de pytest (`smoke`, `auth`, ...) aparecen como **tags**.

## Paso 6. Ejecutar las pruebas
```bash
pytest                 # o pytest -m smoke
```
Al terminar tendrás archivos `*-result.json` y `*-attachment.json` en `reports/allure-results/`.

## Paso 7. Ver el reporte
**Opción rápida (local):** genera el reporte temporal y abre el navegador:
```bash
allure serve reports/allure-results
```
**Opción persistente (para compartir o archivar):**
```bash
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```
> No abras `index.html` con doble clic: el navegador bloquea la carga de datos desde `file://`. Usa `allure open` o súbelo a un servidor (GitHub Pages, Jenkins, etc.).

## Paso 8 (opcional). Historial y tendencias entre corridas
Para ver la gráfica *Trend*, copia el historial del reporte anterior antes de generar el nuevo:
```bash
# Linux/macOS
cp -r reports/allure-report/history reports/allure-results/history
# Windows PowerShell
Copy-Item -Recurse reports\allure-report\history reports\allure-results\history
allure generate reports/allure-results -o reports/allure-report --clean
```

## Paso 9 (opcional). Agregar más información en tus tests
```python
import allure

@allure.story("Login negativo")
@allure.severity(allure.severity_level.NORMAL)
@allure.link("https://rahulshettyacademy.com/client", name="Sitio")
def test_algo(auth_client):
    with allure.step("Preparar datos"):
        ...
    allure.attach("texto libre", name="Nota", attachment_type=allure.attachment_type.TEXT)
```

## Solución de problemas
| Síntoma | Causa / solución |
|---------|------------------|
| `allure: command not found` | El CLI no está en el PATH; reinstala (paso 3) o reinicia la terminal. |
| `JAVA_HOME is not set` | Instala Java (paso 1) y define `JAVA_HOME`. |
| Reporte vacío | Revisa que `reports/allure-results/` tenga `*-result.json` y que ejecutaste pytest desde la raíz del proyecto. |
| `pytest: error: unrecognized arguments: --alluredir` | Falta `pip install allure-pytest` en el entorno virtual activo. |
