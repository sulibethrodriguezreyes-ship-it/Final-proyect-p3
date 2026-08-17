"""HU-08: Marcar una tarea como completada"""

from selenium.webdriver.common.by import By


def _add_task(driver, text):
    driver.find_element(By.ID, "taskInput").send_keys(text)
    driver.find_element(By.ID, "addTaskBtn").click()


def test_completar_tarea_camino_feliz(logged_in_driver):
    """Camino feliz: marcar una tarea como completada le agrega la clase 'completed'"""
    driver = logged_in_driver
    _add_task(driver, "Lavar los platos")

    item = driver.find_element(By.CLASS_NAME, "task-item")
    item.find_element(By.CLASS_NAME, "done-btn").click()

    item = driver.find_element(By.CLASS_NAME, "task-item")
    assert "completed" in item.get_attribute("class")


def test_completar_tarea_prueba_negativa(logged_in_driver):
    """Prueba negativa: volver a pulsar 'Completar' quita el estado completado (toggle)"""
    driver = logged_in_driver
    _add_task(driver, "Sacar la basura")

    item = driver.find_element(By.CLASS_NAME, "task-item")
    item.find_element(By.CLASS_NAME, "done-btn").click()
    item = driver.find_element(By.CLASS_NAME, "task-item")
    assert "completed" in item.get_attribute("class")

    item.find_element(By.CLASS_NAME, "done-btn").click()
    item = driver.find_element(By.CLASS_NAME, "task-item")
    assert "completed" not in item.get_attribute("class")


def test_completar_tarea_prueba_limites(logged_in_driver):
    """Prueba de límites: completar varias tareas no debe afectar el estado de las demás"""
    driver = logged_in_driver
    _add_task(driver, "Tarea uno")
    _add_task(driver, "Tarea dos")
    _add_task(driver, "Tarea tres")

    items = driver.find_elements(By.CLASS_NAME, "task-item")
    items[1].find_element(By.CLASS_NAME, "done-btn").click()

    items = driver.find_elements(By.CLASS_NAME, "task-item")
    assert "completed" not in items[0].get_attribute("class")
    assert "completed" in items[1].get_attribute("class")
    assert "completed" not in items[2].get_attribute("class")
