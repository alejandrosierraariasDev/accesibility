# 🎯 Web Accessibility Testing with Playwright

<div align="center">
  
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0D9E48?style=for-the-badge&logo=pytest&logoColor=white)
</div>

## 📋 Overview
An automated test suite that audits the web accessibility of the Saucedemo demo site. It uses the native Playwright API and Pytest to check compliance with WCAG standards.

## 🚀 Features

- ✅ WCAG 2.1 audit: checks key accessibility principles such as keyboard navigation and semantic structure.
- ⌨️ Navigation checks: keyboard navigation tests for interactive elements.
- 📸 Automatic screenshots: captures the UI at the exact moment of failure for visual debugging.
- 🛠️ Shared code: common test setup in conftest.py and a single audit class.
- 📊 Detailed reports: HTML and text reports.

## 🗂 Project structure

```
accesibility/
├── tests/                      # Tests
│   ├── conftest.py            # Shared Pytest setup
│   └── test_accessibility_audit.py  # Accessibility tests
├── reports/                   # Generated reports
│   ├── assets/                # Assets for the HTML reports
│   ├── errors/                # Failure screenshots
│   └── reporte_completo.html  # HTML test report
├── .gitignore                 # Files ignored by Git
├── pytest.ini                 # Pytest configuration
├── README.md                  # This file
└── requirements.txt           # Project dependencies
```

## 🛠️ Tech stack

- **Python 3.8+**: main language
- **Playwright**: cross-platform browser automation
- **Pytest**: test framework
- **Pytest-html**: detailed reports
- **Pytest-xdist**: parallel test runs
- **Pytest-rerunfailures**: retries for failed tests

## ⚙️ Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/alejandrosierraariasDev/accesibility.git
   cd accesibility
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install the Playwright browsers**
   ```bash
   playwright install
   ```

## 🧪 Running the tests

Run every test:
```bash
pytest tests/ -v --html=reports/test_report.html
```

Run a single test:
```bash
pytest tests/test_accessibility_audit.py::<test_name> -v
```

## 📝 Reports

Accessibility reports are generated in the `reports/` folder after every run. Each report includes:

- The list of accessibility violations
- The impact level of each issue
- Links to documentation on how to fix them
- Screenshots of the offending elements
