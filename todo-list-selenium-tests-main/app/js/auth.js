const VALID_USER = "sulibeth";
const VALID_PASS = "20250010";
const MAX_LEN = 20;

function login() {
    const userInput = document.getElementById("username");
    const passInput = document.getElementById("password");
    const errorMsg = document.getElementById("errorMsg");

    const user = userInput.value.trim();
    const pass = passInput.value;

    errorMsg.textContent = "";

    if (user === "" || pass === "") {
        errorMsg.textContent = "Usuario y contraseña son obligatorios.";
        return;
    }

    if (user.length > MAX_LEN || pass.length > MAX_LEN) {
        errorMsg.textContent = "Usuario o contraseña exceden la longitud máxima (20).";
        return;
    }

    if (user === VALID_USER && pass === VALID_PASS) {
        localStorage.setItem("session", "active");
        window.location.href = "index.html";
    } else {
        errorMsg.textContent = "Usuario o contraseña incorrectos.";
    }
}

document.addEventListener("DOMContentLoaded", function () {
    const passInput = document.getElementById("password");
    const loginBtn = document.getElementById("loginBtn");

    if (passInput) {
        passInput.addEventListener("keyup", function (e) {
            if (e.key === "Enter") login();
        });
    }

    if (loginBtn) {
        loginBtn.addEventListener("click", function (e) {
            e.preventDefault();
            login();
        });
    }
});
