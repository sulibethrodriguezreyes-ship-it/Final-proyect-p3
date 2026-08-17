"""HU: Crear tarea"""

from selenium.webdriver.common.by import By


def test_crear_tarea_camino_feliz(logged_in_driver):
    """Camino feliz: agregar una tarea válida"""
    driver = logged_in_driver
    driver.find_element(By.ID, "taskInput").send_keys("Comprar materiales")
    driver.find_element(By.ID, "addTaskBtn").click()

    tasks = driver.find_elements(By.CLASS_NAME, "task-text")
    assert any(t.text == "Comprar materiales" for t in tasks)


def test_crear_tarea_prueba_negativa(logged_in_driver):
    """Prueba negativa: intentar agregar una tarea vacía no debe crear nada"""
    driver = logged_in_driver
    initial_count = len(driver.find_elements(By.CLASS_NAME, "task-text"))

    driver.find_element(By.ID, "addTaskBtn").click()

    error = driver.find_element(By.ID, "taskError").text
    final_count = len(driver.find_elements(By.CLASS_NAME, "task-text"))

    assert error != ""
    assert final_count == initial_count


def test_crear_tarea_prueba_limites(logged_in_driver):
    """Prueba de límites: texto por debajo del mínimo (menos de 3 caracteres)"""
    driver = logged_in_driver
    driver.find_element(By.ID, "taskInput").send_keys("ab")
    driver.find_element(By.ID, "addTaskBtn").click()

    error = driver.find_element(By.ID, "taskError").text
    assert "3 caracteres" in error
