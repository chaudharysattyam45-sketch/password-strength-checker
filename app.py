from flask import Flask, render_template, request, redirect, url_for
import re
import random
import string

app = Flask(__name__)

COMMON_PASSWORDS = [
    "123456",
    "password",
    "admin",
    "qwerty",
    "abc123"
]


# Generate secure password
def generate_password(length=12):

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    return ''.join(
        random.choice(characters)
        for _ in range(length)
    )


# Check password strength
def check_password(password):

    score = 0

    suggestions = []

    if password.lower() in COMMON_PASSWORDS:

        return "Very Weak", 0, [
            "Password is too common."
        ]

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append(
            "Use at least 8 characters."
        )

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append(
            "Add uppercase letters."
        )

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append(
            "Add lowercase letters."
        )

    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append(
            "Add numbers."
        )

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append(
            "Add special characters."
        )

    if score <= 2:
        strength = "Weak"

    elif score <= 4:
        strength = "Moderate"

    else:
        strength = "Strong"

    return strength, score, suggestions


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        password = request.form["password"]

        result, score, suggestions = check_password(password)

        return render_template(
            "index.html",
            result=result,
            score=score,
            suggestions=suggestions,
            generated_password=generate_password()
        )

    # GET request → clean page
    return render_template(
        "index.html",
        result=None,
        score=None,
        suggestions=[],
        generated_password=generate_password()
    )


if __name__ == "__main__":
    app.run(debug=True)