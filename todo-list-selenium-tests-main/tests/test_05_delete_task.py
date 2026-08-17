"""HU: Eliminar tarea"""

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException


def _add_task(driver, text):
    driver.find_element(By.ID, "taskInput").send_keys(text)
    driver.find_element(By.ID, "addTaskBtn").click()


def test_eliminar_tarea_camino_feliz(logged_in_driver):
    """Camino feliz: eliminar una tarea existente la quita de la lista"""
    driver = logged_in_driver
    _add_task(driver, "Tarea a eliminar")

    driver.find_element(By.CLASS_NAME, "delete-btn").click()

    tasks = [t.text for t in driver.find_elements(By.CLASS_NAME, "task-text")]
    assert "Tarea a eliminar" not in tasks


def test_eliminar_tarea_prueba_negativa(logged_in_driver):
    """Prueba negativa: no debe existir botón de eliminar cuando la lista está vacía"""
    driver = logged_in_driver
    driver.find_element(By.ID, "clearAllBtn").click()

    delete_buttons = driver.find_elements(By.CLASS_NAME, "delete-btn")
    assert len(delete_buttons) == 0


def test_eliminar_tarea_prueba_limites(logged_in_driver):
    """Prueba de límites: eliminar la última tarea deja la lista completamente vacía"""
    driver = logged_in_driver
    _add_task(driver, "Única tarea")

    driver.find_element(By.CLASS_NAME, "delete-btn").click()

    items = driver.find_elements(By.CLASS_NAME, "task-item")
    assert len(items) == 0
