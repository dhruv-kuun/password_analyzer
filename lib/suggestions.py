import random
import string

def generate_suggestions(password, missing_criteria):
    """
    Generates suggestions to improve the given password based on missing criteria.
    """
    suggestions = []
    
    if "length (< 8 characters)" in missing_criteria:
        suggestions.append("Consider using a passphrase made of 3-4 random words (e.g., 'CorrectHorseBatteryStaple').")
        
    if any(c in missing_criteria for c in ["uppercase letters", "lowercase letters", "numbers", "special characters"]):
        # Suggest a simple transformation
        transformed = password
        if "uppercase letters" in missing_criteria and transformed:
            transformed = transformed.capitalize()
        if "numbers" in missing_criteria:
            transformed += str(random.randint(0, 99))
        if "special characters" in missing_criteria:
            special_chars = "!@#$%^&*"
            transformed += random.choice(special_chars)
        if transformed != password:
            suggestions.append(f"Try adding the missing character types. Example: {transformed}")

    if not suggestions:
        suggestions.append("If it's easily guessable, try using a completely random string or a passphrase.")
        
    return suggestions
