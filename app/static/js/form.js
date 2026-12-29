const passwordField = document.querySelector("#password");
const confirmationField = document.querySelector("#confirm_password");
const form = document.querySelector("#signup-form");

if (passwordField && confirmationField) {
    const validatePasswordMatch = () => {
        if (confirmationField.value && confirmationField.value !== passwordField.value) {
            confirmationField.setCustomValidity("As senhas precisam ser iguais.");
        } else {
            confirmationField.setCustomValidity("");
        }
        updateFieldError(confirmationField);
    };

    passwordField.addEventListener("input", validatePasswordMatch);
    confirmationField.addEventListener("input", validatePasswordMatch);
}

const fields = form ? Array.from(form.querySelectorAll("input[required]:not([type='hidden'])")) : [];

function updateFieldError(field) {
    const errorId = `${field.id}-error`;
    let errorElement = document.querySelector(`#${errorId}`);

    if (!errorElement) {
        errorElement = document.createElement("p");
        errorElement.id = errorId;
        errorElement.className = "field-error";
        errorElement.setAttribute("aria-live", "polite");
        field.closest(".field").append(errorElement);
    }

    const message = field.validity.customError
        ? field.validationMessage
        : field.validity.valueMissing
            ? "Este campo é obrigatório."
            : field.validity.typeMismatch
                ? "Informe um valor válido."
                : field.validity.tooShort
                    ? `Use pelo menos ${field.minLength} caracteres.`
                    : "";

    errorElement.textContent = message;
    field.setAttribute("aria-invalid", message ? "true" : "false");
    field.setAttribute("aria-valid", !message && field.value.trim() ? "true" : "false");
    if (message) {
        field.setAttribute("aria-describedby", errorId);
    } else {
        field.removeAttribute("aria-describedby");
    }
}

fields.forEach((field) => {
    field.addEventListener("blur", () => updateFieldError(field));
    field.addEventListener("input", () => updateFieldError(field));
});

if (form) {
    form.addEventListener("submit", (event) => {
        validatePasswordMatch();
        fields.forEach(updateFieldError);

        if (!form.checkValidity()) {
            event.preventDefault();
            const firstInvalidField = form.querySelector('[aria-invalid="true"]');
            if (firstInvalidField) {
                firstInvalidField.focus();
            }
        }
    });
}
