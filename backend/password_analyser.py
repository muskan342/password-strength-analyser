
import re
import math
import getpass

COMMON_PASSWORDS = {
    "123456", "123456789", "password",
    "password123", "qwerty", "admin",
    "admin123", "12345678", "iloveyou",
    "abc123", "welcome", "letmein"
}


def check_common_password(password):
    return password.lower() in COMMON_PASSWORDS


def check_repeated_characters(password):
    if len(password) < 3:
        return False

    return bool(re.search(r"(.)\1{2,}", password))


def check_sequential_patterns(password):
    patterns = [
        "1234", "2345", "3456",
        "4567", "5678", "6789",
        "abcd", "bcde", "cdef",
        "qwer", "asdf", "zxcv"
    ]

    password = password.lower()

    for pattern in patterns:
        if pattern in password or pattern[::-1] in password:
            return True

    return False


def get_character_pool(password):
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26

    if re.search(r"[A-Z]", password):
        pool += 26

    if re.search(r"[0-9]", password):
        pool += 10

    if re.search(r"[^a-zA-Z0-9]", password):
        pool += 32

    return pool


def calculate_entropy(password):
    pool = get_character_pool(password)

    if pool == 0:
        return 0

    return len(password) * math.log2(pool)


def analyse_password(password):
    score = 0
    suggestions = []

    if len(password) >= 16:
        score += 30
    elif len(password) >= 12:
        score += 25
    elif len(password) >= 8:
        score += 15
        suggestions.append("Use at least 12 characters.")
    else:
        suggestions.append("Password is too short. Use at least 12 characters.")

    if re.search(r"[a-z]", password):
        score += 15
    else:
        suggestions.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        score += 15
    else:
        suggestions.append("Add uppercase letters.")

    if re.search(r"[0-9]", password):
        score += 15
    else:
        suggestions.append("Include numbers.")

    if re.search(r"[^a-zA-Z0-9]", password):
        score += 15
    else:
        suggestions.append("Include special characters.")

    if check_common_password(password):
        score = min(score, 10)
        suggestions.append("Avoid commonly used passwords.")

    if check_repeated_characters(password):
        score -= 15
        suggestions.append("Avoid repeated character patterns.")

    if check_sequential_patterns(password):
        score -= 15
        suggestions.append("Avoid sequential character patterns.")

    score = max(0, min(score, 100))

    if score < 30:
        strength = "Very Weak"
    elif score < 50:
        strength = "Weak"
    elif score < 70:
        strength = "Moderate"
    elif score < 90:
        strength = "Strong"
    else:
        strength = "Very Strong"

    entropy = calculate_entropy(password)

    return score, strength, suggestions, entropy


def display_results(password):
    score, strength, suggestions, entropy = analyse_password(password)

    print("\n========== PASSWORD REPORT ==========")
    print("Password Length:", len(password))
    print("Security Score:", str(score) + "/100")
    print("Password Strength:", strength)
    print("Estimated Entropy:", round(entropy, 2), "bits")

    print("\nSuggestions:")

    if not suggestions:
        print("Your password passed all implemented checks.")
    else:
        for suggestion in suggestions:
            print("-", suggestion)

    print("=====================================")


def main():
    print("\nPASSWORD STRENGTH ANALYSER")
    print("--------------------------")

    password = getpass.getpass("Enter password to analyse: ")

    if not password:
        print("Password cannot be empty.")
        return

    display_results(password)


if __name__ == "__main__":
    main()

