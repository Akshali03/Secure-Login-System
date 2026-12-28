
// ===================================
// GET HTML ELEMENTS
// ===================================

const registerForm = document.getElementById("registerForm");

const password = document.getElementById("password");

const confirmPassword = document.getElementById("confirm_password");

const strengthBar = document.getElementById("strengthBar");

const strengthText = document.getElementById("strengthText");

const matchMessage = document.getElementById("matchMessage");

const clientError = document.getElementById("clientError");

const registerBtn = document.getElementById("registerBtn");


// ===================================
// PASSWORD VALIDATION
// ===================================

function checkRequirements(value) {

    const byteLength = new TextEncoder().encode(value).length;

    return {

        length: value.length >= 8,

        upper: /[A-Z]/.test(value),

        lower: /[a-z]/.test(value),

        number: /[0-9]/.test(value),

        special: /[^A-Za-z0-9\s]/.test(value),

        bytes: byteLength <= 72

    };

}


// ===================================
// UPDATE PASSWORD STRENGTH
// ===================================

function updateStrength() {

    const value = password.value;

    const checks = checkRequirements(value);

    document.getElementById("reqLength")
        .classList.toggle("valid", checks.length);

    document.getElementById("reqUpper")
        .classList.toggle("valid", checks.upper);

    document.getElementById("reqLower")
        .classList.toggle("valid", checks.lower);

    document.getElementById("reqNumber")
        .classList.toggle("valid", checks.number);

    document.getElementById("reqSpecial")
        .classList.toggle("valid", checks.special);

    document.getElementById("reqBytes")
        .classList.toggle("valid", value.length > 0 && checks.bytes);

    const score = [
        checks.length,
        checks.upper,
        checks.lower,
        checks.number,
        checks.special
    ].filter(Boolean).length;

    if (value.length === 0) {

        strengthBar.style.width = "0%";

        strengthText.textContent =
            "Password strength: Not entered";

        strengthText.style.color = "#64748b";

        return;

    }

    if (!checks.bytes) {

        strengthBar.style.width = "100%";

        strengthBar.style.background = "#dc2626";

        strengthText.textContent =
            "Password exceeds 72 UTF-8 bytes";

        strengthText.style.color = "#dc2626";

        return;

    }

    const percentage = score * 20;

    strengthBar.style.width = percentage + "%";

    if (score <= 2) {

        strengthBar.style.background = "#dc2626";

        strengthText.textContent =
            "Password strength: Weak";

        strengthText.style.color = "#dc2626";

    } else if (score < 5) {

        strengthBar.style.background = "#f59e0b";

        strengthText.textContent =
            "Password strength: Medium";

        strengthText.style.color = "#d97706";

    } else {

        strengthBar.style.background = "#16a34a";

        strengthText.textContent =
            "Password strength: Meets requirements";

        strengthText.style.color = "#16a34a";

    }

}


// ===================================
// CHECK CONFIRM PASSWORD
// ===================================

function checkPasswordMatch() {

    if (confirmPassword.value === "") {

        matchMessage.textContent = "";

        matchMessage.className = "match-message";

        return false;

    }

    if (password.value === confirmPassword.value) {

        matchMessage.textContent =
            "✓ Passwords match";

        matchMessage.className =
            "match-message valid";

        return true;

    }

    matchMessage.textContent =
        "✗ Passwords do not match";

    matchMessage.className =
        "match-message invalid";

    return false;

}


// ===================================
// SHOW / HIDE PASSWORD
// ===================================

document.querySelectorAll(".toggle-password")
    .forEach(function(button) {

        button.addEventListener("click", function() {

            const targetId = button.dataset.target;

            const input = document.getElementById(targetId);

            const isHidden = input.type === "password";

            input.type = isHidden ? "text" : "password";

            button.textContent = isHidden ? "Hide" : "Show";

            button.setAttribute(
                "aria-label",
                (isHidden ? "Hide " : "Show ") + targetId
            );

        });

    });


// ===================================
// LIVE INPUT EVENTS
// ===================================

password.addEventListener("input", function() {

    updateStrength();

    checkPasswordMatch();

});

confirmPassword.addEventListener(
    "input",
    checkPasswordMatch
);


// ===================================
// FORM SUBMISSION
// ===================================

registerForm.addEventListener("submit", function(event) {

    clientError.hidden = true;

    const checks = checkRequirements(password.value);

    const allValid = Object.values(checks).every(Boolean);

    if (!allValid) {

        event.preventDefault();

        clientError.textContent =
            "Please complete all password requirements.";

        clientError.hidden = false;

        return;

    }

    if (!checkPasswordMatch()) {

        event.preventDefault();

        clientError.textContent =
            "Passwords do not match.";

        clientError.hidden = false;

        return;

    }

    // Allow normal POST request to Flask

    registerBtn.disabled = true;

    registerBtn.textContent = "Creating Account...";

});


// Initialize password indicators

updateStrength();