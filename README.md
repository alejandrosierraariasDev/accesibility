# 🎯 Pruebas de Accesibilidad Web con Playwright

<div align="center">
  
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0D9E48?style=for-the-badge&logo=pytest&logoColor=white)
</div>

## 📋 Descripción
Esta es una suite de pruebas automatizadas para auditar la accesibilidad web del sitio de demostración Saucedemo. El proyecto utiliza la API nativa de Playwright y Pytest para verificar el cumplimiento de los estándares de las WCAG.
## 🚀 Características

- ✅ Auditoría de WCAG 2.1: Verificación de principios clave de accesibilidad, como la navegación por teclado y la estructura semántica.
- ⌨️ Validación de navegación: Pruebas de navegación por teclado para elementos interactivos.
- 📸 Capturas de pantalla automáticas: Captura de la UI en el momento exacto del fallo para una depuración visual.
- 🛠️ Centralización de código: Configuración de pruebas compartida con conftest.py y una clase de auditoría unificada.
- 📊 Informes detallados: Generación de informes HTML y de texto.
## 🗂 Estructura del Proyecto

```
accesibility/
├── tests/                      # Directorio de pruebas
│   ├── conftest.py            # Configuración compartida de Pytest
│   └── test_accessibility_audit.py  # Pruebas de accesibilidad
├── reports/                   # Reportes generados
│   ├── assets/                # Recivos para los reportes HTML
│   ├── errors/                # Capturas de pantalla de errores
│   └── reporte_completo.html  # Reporte HTML de las pruebas
├── .gitignore                 # Archivos ignorados por Git
├── pytest.ini                 # Configuración de Pytest
├── README.md                  # Este archivo
└── requirements.txt           # Dependencias del proyecto
```

## 🛠️ Tecnologías Utilizadas

- **Python 3.8+** - Lenguaje principal
- **Playwright** - Automatización de navegador multi-plataforma
- **Pytest** - Framework de pruebas
- **Pytest-html** - Generación de informes detallados
- **Pytest-xdist** - Ejecución paralela de pruebas
- **Pytest-rerunfailures** - Reintento de pruebas fallidas

## ⚙️ Configuración

1. **Clonar el repositorio**
   ```bash
   git clone https://github.com/alejandrosierraariasDev/accesibility.git
   cd accesibility
   ```

2. **Crear y activar entorno virtual**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # En Windows: .venv\Scripts\activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Instalar navegadores para Playwright**
   ```bash
   playwright install
   ```

## 🧪 Ejecutar Pruebas

Para ejecutar todas las pruebas:
```bash
pytest tests/ -v --html=reports/test_report.html
```

Para ejecutar una prueba específica:
```bash
pytest tests/test_accesibilidad.py::test_nombre_del_test -v
```



## 📝 Reportes

Los informes de accesibilidad se generan automáticamente en el directorio `reports/` después de cada ejecución. Cada informe incluye:

- Lista de violaciones de accesibilidad
- Nivel de impacto de cada problema
- Enlaces a documentación para solucionar los problemas
- Captura de los elementos problemáticos

