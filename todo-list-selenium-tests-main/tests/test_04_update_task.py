"""HU: Editar tarea"""

from selenium.webdriver.common.by import By


def _add_task(driver, text):
    driver.find_element(By.ID, "taskInput").send_keys(text)
    driver.find_element(By.ID, "addTaskBtn").click()


def test_editar_tarea_camino_feliz(logged_in_driver):
    """Camino feliz: editar el texto de una tarea y guardarlo"""
    driver = logged_in_driver
    _add_task(driver, "Tarea original")

    driver.find_element(By.CLASS_NAME, "edit-btn").click()
    edit_input = driver.find_element(By.CLASS_NAME, "edit-input")
    edit_input.clear()
    edit_input.send_keys("Tarea editada")
    driver.find_element(By.CLASS_NAME, "save-btn").click()

    tasks = [t.text for t in driver.find_elements(By.CLASS_NAME, "task-text")]
    assert "Tarea editada" in tasks
    assert "Tarea original" not in tasks


def test_editar_tarea_prueba_negativa(logged_in_driver):
    """Prueba negativa: dejar el campo de edición vacío no debe guardar el cambio"""
    driver = logged_in_driver
    _add_task(driver, "Tarea a proteger")

    driver.find_element(By.CLASS_NAME, "edit-btn").click()
    edit_input = driver.find_element(By.CLASS_NAME, "edit-input")
    edit_input.clear()
    driver.find_element(By.CLASS_NAME, "save-btn").click()

    error = driver.find_element(By.ID, "taskError").text
    assert "3 caracteres" in error


def test_editar_tarea_prueba_limites(logged_in_driver):
    """Prueba de límites: editar con exactamente el mínimo permitido (3 caracteres)"""
    driver = logged_in_driver
    _add_task(driver, "Tarea larga inicial")

    driver.find_element(By.CLASS_NAME, "edit-btn").click()
    edit_input = driver.find_element(By.CLASS_NAME, "edit-input")
    edit_input.clear()
    edit_input.send_keys("abc")
    driver.find_element(By.CLASS_NAME, "save-btn").click()

    tasks = [t.text for t in driver.find_elements(By.CLASS_NAME, "task-text")]
    assert "abc" in tasks
