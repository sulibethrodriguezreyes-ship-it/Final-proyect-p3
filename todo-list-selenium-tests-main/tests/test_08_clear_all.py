"""HU-07: Limpiar todas las tareas"""

from selenium.webdriver.common.by import By


def _add_task(driver, text):
    driver.find_element(By.ID, "taskInput").send_keys(text)
    driver.find_element(By.ID, "addTaskBtn").click()


def test_borrar_todo_camino_feliz(logged_in_driver):
    """Camino feliz: borrar todo vacía la lista de tareas"""
    driver = logged_in_driver
    _add_task(driver, "Tarea A")
    _add_task(driver, "Tarea B")
    assert len(driver.find_elements(By.CLASS_NAME, "task-item")) == 2

    driver.find_element(By.ID, "clearAllBtn").click()

    assert len(driver.find_elements(By.CLASS_NAME, "task-item")) == 0


def test_borrar_todo_prueba_negativa(logged_in_driver):
    """Prueba negativa: borrar todo con la lista ya vacía no debe generar error"""
    driver = logged_in_driver
    assert len(driver.find_elements(By.CLASS_NAME, "task-item")) == 0

    driver.find_element(By.ID, "clearAllBtn").click()

    assert len(driver.find_elements(By.CLASS_NAME, "task-item")) == 0


def test_borrar_todo_prueba_limites(logged_in_driver):
    """Prueba de límites: borrar todo también limpia el almacenamiento en localStorage"""
    driver = logged_in_driver
    _add_task(driver, "Tarea A")
    _add_task(driver, "Tarea B")
    _add_task(driver, "Tarea C")

    driver.find_element(By.ID, "clearAllBtn").click()

    stored = driver.execute_script("return localStorage.getItem('tasks');")
    assert stored == "[]"
