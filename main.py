import re
import random
import string
from colorama import Fore, Style, init

# Initialize colorama
init()

# Common weak passwords
COMMON_PASSWORDS = [
    "123456",
    "password",
    "admin",
    "qwerty",
    "abc123",
    "welcome"
]


# Function to generate strong password
def generate_strong_password(length=12):

    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice(string.punctuation)

    remaining = ''.join(
        random.choice(
            string.ascii_letters +
            string.digits +
            string.punctuation
        )
        for _ in range(length - 4)
    )

    password = list(upper + lower + digit + special + remaining)

    random.shuffle(password)

    return ''.join(password)


# Function to check password strength
def check_password_strength(password):

    score = 0
    suggestions = []

    # Common password check
    if password.lower() in COMMON_PASSWORDS:
        return "Very Weak", 0, [
            "Password is too common."
        ]

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Number check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    # Strength levels
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    return strength, score, suggestions


# Main program
def main():

    print(Fore.CYAN + "=" * 55)
    print("         🔐 PASSWORD STRENGTH CHECKER 🔐")
    print("=" * 55)

    # Generate sample secure password
    generated_password = generate_strong_password()

    print(Fore.GREEN + f"\nSuggested Secure Password: {generated_password}")

    # User input
    password = input(Fore.WHITE + "\nEnter your password: ")

    # Analyze password
    strength, score, suggestions = check_password_strength(password)

    print(Fore.CYAN + "\n--- PASSWORD ANALYSIS ---")

    # Strength output with colors
    if strength == "Very Weak":
        print(Fore.RED + f"Strength Level : {strength} ❌")

    elif strength == "Weak":
        print(Fore.RED + f"Strength Level : {strength} ❌")

    elif strength == "Moderate":
        print(Fore.YELLOW + f"Strength Level : {strength} ⚠️")

    else:
        print(Fore.GREEN + f"Strength Level : {strength} ✅")

    # Score display
    print(Fore.CYAN + f"Security Score : {score}/5")

    # Suggestions
    if suggestions:

        print(Fore.MAGENTA + "\nSuggestions to Improve:")

        for tip in suggestions:
            print(Fore.WHITE + f"• {tip}")

    else:
        print(Fore.GREEN + "\nExcellent Password Security 🎉")

    print(Fore.CYAN + "\nThank you for using the Password Checker.")
    print("=" * 55)

    # Reset terminal color
    print(Style.RESET_ALL)


# Run program
if __name__ == "__main__":
    main()