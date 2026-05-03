import re

def evaluate_complexity(password):
    """
    Evaluates basic complexity rules and returns missing requirements.
    Rules:
    - Minimum length 8
    - Contains at least one lowercase letter
    - Contains at least one uppercase letter
    - Contains at least one digit
    - Contains at least one special character
    """
    missing = []
    if len(password) < 8:
        missing.append("length (< 8 characters)")
    if not re.search(r"[a-z]", password):
        missing.append("lowercase letters")
    if not re.search(r"[A-Z]", password):
        missing.append("uppercase letters")
    if not re.search(r"\d", password):
        missing.append("numbers")
    if not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]", password):
        missing.append("special characters")
        
    return missing
