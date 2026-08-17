# Fixtures compartidas: servidor local, driver de Chrome y capturas automáticas.

import os
import socket
import threading
import http.server
import functools
import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

APP_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "app"))
SCREENSHOTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "screenshots"))
PORT = 8000
BASE_URL = f"http://localhost:{PORT}"

os.makedirs(SCREENSHOTS_DIR, exist_ok=True)


def _port_open(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(("localhost", port)) == 0


@pytest.fixture(scope="session", autouse=True)
def http_server():
    """Levanta un servidor HTTP simple para servir la app durante toda la sesión de pruebas."""
    if _port_open(PORT):
        yield BASE_URL
        return

    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP_DIR)
    httpd = http.server.ThreadingHTTPServer(("localhost", PORT), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    time.sleep(0.5)

    yield BASE_URL

    httpd.shutdown()
    httpd.server_close()


@pytest.fixture
def driver():
    """Crea una instancia de Chrome (headless) para cada prueba."""
    options = Options()
    # options.add_argument("--headless=new")  # descomentar si no necesitas ver el navegador
    options.add_argument("--window-size=1280,900")
    options.add_argument("--disable-notifications")

    service = Service(ChromeDriverManager().install())
    drv = webdriver.Chrome(service=service, options=options)
    drv.implicitly_wait(5)

    yield drv

    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Toma una captura de pantalla automática al finalizar cada test (setup/call/teardown)."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        drv = item.funcargs.get("driver")
        if drv is not None:
            status = "PASSED" if report.passed else "FAILED"
            filename = f"{item.name}_{status}.png"
            path = os.path.join(SCREENSHOTS_DIR, filename)
            try:
                drv.save_screenshot(path)
            except Exception as e:
                print(f"No se pudo guardar la captura para {item.name}: {e}")


@pytest.fixture
def logged_in_driver(driver, http_server):
    """Devuelve un driver ya autenticado y en la vista principal (index.html)."""
    driver.get(f"{http_server}/login.html")
    driver.find_element("id", "username").send_keys("sulibeth")
    driver.find_element("id", "password").send_keys("20250010")
    driver.find_element("id", "loginBtn").click()
    return driver
