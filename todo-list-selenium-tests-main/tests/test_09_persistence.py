"""HU-09: Conservar tareas entre visitas"""

from selenium.webdriver.common.by import By


def _add_task(driver, text):
    driver.find_element(By.ID, "taskInput").send_keys(text)
    driver.find_element(By.ID, "addTaskBtn").click()


def test_persistencia_camino_feliz(logged_in_driver):
    """Camino feliz: una tarea creada se conserva después de recargar la página"""
    driver = logged_in_driver
    _add_task(driver, "Estudiar para el examen")

    driver.refresh()

    tasks = driver.find_elements(By.CLASS_NAME, "task-text")
    assert any(t.text == "Estudiar para el examen" for t in tasks)


def test_persistencia_prueba_negativa(logged_in_driver):
    """Prueba negativa: una lista vacía se conserva vacía después de recargar"""
    driver = logged_in_driver
    assert len(driver.find_elements(By.CLASS_NAME, "task-item")) == 0

    driver.refresh()

    assert len(driver.find_elements(By.CLASS_NAME, "task-item")) == 0


def test_persistencia_prueba_limites(logged_in_driver):
    """Prueba de límites: el estado 'completada' de una tarea también persiste tras recargar"""
    driver = logged_in_driver
    _add_task(driver, "Pagar la factura")

    item = driver.find_element(By.CLASS_NAME, "task-item")
    item.find_element(By.CLASS_NAME, "done-btn").click()

    driver.refresh()

    item = driver.find_element(By.CLASS_NAME, "task-item")
    assert "completed" in item.get_attribute("class")
