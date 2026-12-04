# Proyecto Final — Automation Testing (UI & API)

Suite de pruebas automatizadas desarrollada con **Python**, **Pytest**, **Selenium WebDriver** y **Requests**, aplicando el patron **Page Object Model (POM)**, pruebas guiadas por datos en **JSON**, logging centralizado, reportes HTML y automatizacion con **GitHub Actions**.

## Tecnologias y herramientas

- **Lenguaje:** Python 3
- **Pruebas UI:** Selenium WebDriver + Pytest (SauceDemo)
- **Pruebas API:** Requests + Pytest (JSONPlaceholder)
- **Arquitectura:** Page Object Model (POM) y datos externos en `data/`
- **Reportes y logs:** `pytest-html` (`reports/report.html`) y logger centralizado (`reports/test.log`)
- **CI/CD:** GitHub Actions (`.github/workflows/ci.yml`)

## Estructura del proyecto

- `.github/workflows/ci.yml`: Pipeline de integracion continua
- `data/`: Datos de prueba en JSON (`ui_users.json`, `api_payloads.json`)
- `pages/`: Clases Page Object Model (`login_page.py`, `inventory_page.py`, `cart_page.py`, `checkout_page.py`, `checkout_overview_page.py`, `checkout_complete_page.py`)
- `tests/ui/`: Pruebas funcionales end-to-end sobre SauceDemo
- `tests/api/`: Pruebas de endpoints REST sobre JSONPlaceholder
- `utils/logger.py`: Configuracion de logging
- `conftest.py`: Fixtures de Pytest y manejo de WebDriver
- `pytest.ini`: Configuracion de ejecucion y reportes
- `requirements.txt`: Dependencias del proyecto

## Ejecucion local

1. Crear y activar el entorno virtual e instalar dependencias:
   - `python -m venv .venv`
   - `source .venv/Scripts/activate`
   - `pip install -r requirements.txt`

2. Ejecutar toda la suite de pruebas:
   - `pytest`

Al finalizar, el reporte HTML queda disponible en `reports/report.html` y el registro de ejecucion en `reports/test.log`.

## Autor

Brian Paez
