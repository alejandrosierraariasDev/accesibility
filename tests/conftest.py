import pytest
from playwright.sync_api import sync_playwright
import os
from datetime import datetime

def pytest_configure(config):
    config.addinivalue_line(
        "markers", "accessibility: mark a test as an accessibility test."
    )

@pytest.fixture(scope="session", params=["chromium", "firefox", "webkit"])
def browser(request):
    browser_name = request.param
    with sync_playwright() as p:
        if browser_name == "chromium":
            browser = p.chromium.launch(headless=True)
        elif browser_name == "firefox":
            browser = p.firefox.launch(headless=True)
        elif browser_name == "webkit":
            browser = p.webkit.launch(headless=True)
        else:
            raise ValueError(f"Navegador no soportado: {browser_name}")

        yield browser
        browser.close()

@pytest.fixture(scope="function")
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

@pytest.fixture(scope="function")
def logged_in_page(page):
    page.goto("https://www.saucedemo.com/")
    page.fill("input#user-name", "standard_user")
    page.fill("input#password", "secret_sauce")
    page.click("input#login-button")
    page.wait_for_url("https://www.saucedemo.com/inventory.html")
    page.wait_for_load_state('networkidle')
    return page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.failed:
        errors_dir = "reports/errors"
        os.makedirs(errors_dir, exist_ok=True)

        # Intenta capturar la página de Playwright si la fixture 'page' está disponible.
        page = item.funcargs.get('page')
        if page:
            try:
                # Crea un nombre de archivo único con fecha y nombre de test.
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                test_name = report.nodeid.replace("::", "_").replace("/", "_").replace(".py", "")
                filename = f"{test_name}_{timestamp}.png"
                file_path = os.path.join(errors_dir, filename)

                # Captura la pantalla y la guarda en la ruta especificada.
                page.screenshot(path=file_path)
                print(f"\n¡Test fallido! Captura de pantalla del error guardada en: {file_path}")

            except Exception as e:
                print(f"\nNo se pudo guardar la captura de pantalla del error: {e}")

        # El resto del código para guardar el informe de texto
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        test_name = report.nodeid.replace("::", "_").replace("/", "_").replace(".py", "")
        filename = f"{test_name}_{timestamp}.txt"
        file_path = os.path.join(errors_dir, filename)

        with open(file_path, "w") as f:
            f.write(f"Error en el test: {report.nodeid}\n")
            f.write("----------------------------------------\n")
            f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("----------------------------------------\n\n")

            if report.longreprtext:
                f.write(report.longreprtext)

        print(f"\n¡Test fallido! Informe de error guardado en: {file_path}")