import re

def check_password_strength(password):
    score = 0
    suggestions = []

    # Length
    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    # Number
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add a number.")

    # Special Character
    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    common_passwords = [
        "password",
        "12345678",
        "password123",
        "admin",
        "qwerty",
        "welcome"
    ]

    if password.lower() in common_passwords:
        return "Weak", 0, ["This is a very common password. Choose a unique password."]

    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score, suggestions