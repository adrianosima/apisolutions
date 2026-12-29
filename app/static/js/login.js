const loginForm = document.querySelector("#login-form");

if (loginForm) {
    const emailInput = loginForm.querySelector("#login-email");
    const passwordInput = loginForm.querySelector("#login-password");
    const passwordToggle = loginForm.querySelector("#password-toggle");
    const fields = [emailInput, passwordInput];

    function updateFieldError(input) {
        const error = document.querySelector(`#${input.id}-error`);
        let message = "";

        if (input.validity.valueMissing) {
            message = "Preencha este campo.";
        } else if (input.validity.typeMismatch) {
            message = "Informe um e-mail válido.";
        }

        error.textContent = message;
        input.setAttribute("aria-invalid", message ? "true" : "false");
        input.setAttribute("aria-valid", !message && input.value.trim() ? "true" : "false");

        if (message) {
            input.setAttribute("aria-describedby", error.id);
        } else {
            input.removeAttribute("aria-describedby");
        }

        return !message;
    }

    fields.forEach((input) => {
        input.addEventListener("blur", () => updateFieldError(input));
        input.addEventListener("input", () => {
            if (input.getAttribute("aria-invalid") === "true" || input.value) {
                updateFieldError(input);
            }
        });
    });

    passwordToggle.addEventListener("click", () => {
        const showingPassword = passwordInput.type === "password";
        passwordInput.type = showingPassword ? "text" : "password";
        passwordToggle.setAttribute("aria-pressed", String(showingPassword));
        passwordToggle.setAttribute("aria-label", showingPassword ? "Ocultar senha" : "Mostrar senha");
    });

    loginForm.addEventListener("submit", (event) => {
        const isValid = fields.map(updateFieldError).every(Boolean);
        if (!isValid) {
            event.preventDefault();
            fields.find((input) => !input.validity.valid).focus();
        }
    });
}
