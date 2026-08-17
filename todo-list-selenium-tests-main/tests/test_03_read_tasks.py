"""HU: Listar tareas"""

from selenium.webdriver.common.by import By


def _add_task(driver, text):
    driver.find_element(By.ID, "taskInput").send_keys(text)
    driver.find_element(By.ID, "addTaskBtn").click()


def test_listar_tareas_camino_feliz(logged_in_driver):
    """Camino feliz: las tareas agregadas se listan correctamente"""
    driver = logged_in_driver
    _add_task(driver, "Tarea uno")
    _add_task(driver, "Tarea dos")

    tasks = [t.text for t in driver.find_elements(By.CLASS_NAME, "task-text")]
    assert "Tarea uno" in tasks
    assert "Tarea dos" in tasks


def test_listar_tareas_prueba_negativa(logged_in_driver):
    """Prueba negativa: lista vacía no debe mostrar elementos <li>"""
    driver = logged_in_driver
    driver.find_element(By.ID, "clearAllBtn").click()

    items = driver.find_elements(By.CLASS_NAME, "task-item")
    assert len(items) == 0


def test_listar_tareas_prueba_limites(logged_in_driver):
    """Prueba de límites: agregar una tarea con el máximo de caracteres permitido (50)"""
    driver = logged_in_driver
    texto_50 = "T" * 50
    _add_task(driver, texto_50)

    tasks = [t.text for t in driver.find_elements(By.CLASS_NAME, "task-text")]
    assert texto_50 in tasks
