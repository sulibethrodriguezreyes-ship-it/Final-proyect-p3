"""HU: Login"""

from selenium.webdriver.common.by import By


def test_login_camino_feliz(driver, http_server):
    """Camino feliz: credenciales correctas → accede a index.html"""
    driver.get(f"{http_server}/login.html")
    driver.find_element(By.ID, "username").send_keys("sulibeth")
    driver.find_element(By.ID, "password").send_keys("20250010")
    driver.find_element(By.ID, "loginBtn").click()

    assert "index.html" in driver.current_url
    assert driver.find_element(By.ID, "taskList").is_displayed()


def test_login_prueba_negativa(driver, http_server):
    """Prueba negativa: contraseña incorrecta → muestra mensaje de error y no navega"""
    driver.get(f"{http_server}/login.html")
    driver.find_element(By.ID, "username").send_keys("sulibeth")
    driver.find_element(By.ID, "password").send_keys("password_incorrecta")
    driver.find_element(By.ID, "loginBtn").click()

    error = driver.find_element(By.ID, "errorMsg").text
    assert "incorrectos" in error.lower()
    assert "login.html" in driver.current_url


def test_login_prueba_limites_campos_vacios(driver, http_server):
    """Prueba de límites: envío del formulario con campos vacíos"""
    driver.get(f"{http_server}/login.html")
    driver.find_element(By.ID, "loginBtn").click()

    error = driver.find_element(By.ID, "errorMsg").text
    assert "obligatorios" in error.lower()
    assert "login.html" in driver.current_url
