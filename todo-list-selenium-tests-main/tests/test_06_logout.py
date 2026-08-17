"""HU-02: Cerrar sesión"""

from selenium.webdriver.common.by import By


def test_logout_camino_feliz(logged_in_driver):
    """Camino feliz: cerrar sesión elimina la sesión y regresa al login"""
    driver = logged_in_driver
    driver.find_element(By.ID, "logoutBtn").click()

    assert "login.html" in driver.current_url
    session = driver.execute_script("return localStorage.getItem('session');")
    assert session is None


def test_logout_prueba_negativa(logged_in_driver):
    """Prueba negativa: tras cerrar sesión, no debe poder entrar directo a index.html"""
    driver = logged_in_driver
    base_url = driver.current_url.rsplit("/", 1)[0]

    driver.find_element(By.ID, "logoutBtn").click()
    assert "login.html" in driver.current_url

    driver.get(f"{base_url}/index.html")
    assert "login.html" in driver.current_url


def test_logout_prueba_limites(logged_in_driver):
    """Prueba de límites: tras cerrar sesión, la sesión queda eliminada y una
    recarga posterior fuerza el regreso al login, incluso si el navegador
    restaura visualmente la página anterior desde el caché (bfcache) al usar 'atrás'."""
    driver = logged_in_driver

    driver.find_element(By.ID, "logoutBtn").click()
    assert "login.html" in driver.current_url

    driver.back()
    # Chrome puede restaurar index.html desde bfcache sin re-ejecutar su JS,
    # así que no dependemos de la URL aquí. Lo que importa es que la sesión
    # ya no exista y que una recarga real vuelva a aplicar la protección.
    session = driver.execute_script("return localStorage.getItem('session');")
    assert session is None

    driver.refresh()
    assert "login.html" in driver.current_url