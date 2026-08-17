const STORAGE_KEY = "tasks";
const MIN_LEN = 3;
const MAX_LEN = 50;

document.addEventListener("DOMContentLoaded", function () {
    if (localStorage.getItem("session") !== "active") {
        window.location.href = "login.html";
        return;
    }
    renderTasks();
});

function logout() {
    localStorage.removeItem("session");
    window.location.href = "login.html";
}

function getTasks() {
    const data = localStorage.getItem(STORAGE_KEY);
    return data ? JSON.parse(data) : [];
}

function saveTasks(tasks) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
}

function renderTasks() {
    const list = document.getElementById("taskList");
    list.innerHTML = "";
    const tasks = getTasks();

    tasks.forEach(function (task, index) {
        list.appendChild(buildTaskElement(task, index));
    });
}

function buildTaskElement(task, index) {
    const li = document.createElement("li");
    li.classList.add("task-item");
    li.dataset.index = index;
    if (task.completed) li.classList.add("completed");

    const span = document.createElement("span");
    span.textContent = task.text;
    span.classList.add("task-text");

    const doneButton = document.createElement("button");
    doneButton.textContent = "Completar";
    doneButton.classList.add("done-btn");
    doneButton.addEventListener("click", function () {
        toggleComplete(index);
    });

    const editButton = document.createElement("button");
    editButton.textContent = "Editar";
    editButton.classList.add("edit-btn");
    editButton.addEventListener("click", function () {
        startEdit(li, index, task.text);
    });

    const deleteButton = document.createElement("button");
    deleteButton.textContent = "Eliminar";
    deleteButton.classList.add("delete-btn");
    deleteButton.addEventListener("click", function () {
        deleteTask(index);
    });

    li.appendChild(span);
    li.appendChild(doneButton);
    li.appendChild(editButton);
    li.appendChild(deleteButton);

    return li;
}

function addTask() {
    const input = document.getElementById("taskInput");
    const errorEl = document.getElementById("taskError");
    const text = input.value.trim();
    errorEl.textContent = "";

    if (text.length < MIN_LEN) {
        errorEl.textContent = "La tarea debe tener al menos 3 caracteres.";
        return;
    }
    if (text.length > MAX_LEN) {
        errorEl.textContent = "La tarea no puede exceder 50 caracteres.";
        return;
    }

    const tasks = getTasks();
    tasks.push({ text: text, completed: false });
    saveTasks(tasks);
    renderTasks();

    input.value = "";
}

function toggleComplete(index) {
    const tasks = getTasks();
    tasks[index].completed = !tasks[index].completed;
    saveTasks(tasks);
    renderTasks();
}

function startEdit(li, index, currentText) {
    li.innerHTML = "";

    const input = document.createElement("input");
    input.type = "text";
    input.value = currentText;
    input.maxLength = MAX_LEN;
    input.classList.add("edit-input");

    const saveButton = document.createElement("button");
    saveButton.textContent = "Guardar";
    saveButton.classList.add("save-btn");
    saveButton.addEventListener("click", function () {
        saveEdit(index, input.value.trim());
    });

    const cancelButton = document.createElement("button");
    cancelButton.textContent = "Cancelar";
    cancelButton.classList.add("cancel-btn");
    cancelButton.addEventListener("click", function () {
        renderTasks();
    });

    li.appendChild(input);
    li.appendChild(saveButton);
    li.appendChild(cancelButton);
    input.focus();
}

function saveEdit(index, newText) {
    const errorEl = document.getElementById("taskError");
    errorEl.textContent = "";

    if (newText.length < MIN_LEN) {
        errorEl.textContent = "La tarea debe tener al menos 3 caracteres.";
        return;
    }
    if (newText.length > MAX_LEN) {
        errorEl.textContent = "La tarea no puede exceder 50 caracteres.";
        return;
    }

    const tasks = getTasks();
    tasks[index].text = newText;
    saveTasks(tasks);
    renderTasks();
}

function deleteTask(index) {
    const tasks = getTasks();
    tasks.splice(index, 1);
    saveTasks(tasks);
    renderTasks();
}

function clearAll() {
    saveTasks([]);
    renderTasks();
}
