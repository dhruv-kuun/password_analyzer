import os
import zxcvbn
import math
from lib.criteria import evaluate_complexity
from lib.suggestions import generate_suggestions

# Get the absolute path to the data file so it works from anywhere
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "common_pwds.txt")

def load_common_passwords(filepath=DATA_FILE):
    """Loads common passwords from a text file."""
    try:
        with open(filepath, "r") as f:
            return set(line.strip() for line in f if line.strip())
    except FileNotFoundError:
        return set()

COMMON_PASSWORDS = load_common_passwords()

def calculate_entropy(password):
    """Calculates the Shannon entropy of the password."""
    if not password:
        return 0
    charset_size = 0
    if any(c.islower() for c in password): charset_size += 26
    if any(c.isupper() for c in password): charset_size += 26
    if any(c.isdigit() for c in password): charset_size += 10
    if any(not c.isalnum() for c in password): charset_size += 32
    
    if charset_size == 0:
        return 0
    
    # Entropy = Length * log2(Charset Size)
    entropy = len(password) * math.log2(charset_size)
    return round(entropy, 2)

def analyze_password(password):
    """
    Analyzes a password for strength, entropy, complexity, and commonality.
    Returns a dictionary of results.
    """
    if not password:
        return {
            "score": 0,
            "feedback": {"warning": "Password is empty.", "suggestions": []},
            "entropy": 0,
            "missing_criteria": ["length (< 8 characters)", "lowercase letters", "uppercase letters", "numbers", "special characters"],
            "is_common": False,
            "suggestions": generate_suggestions("", ["length (< 8 characters)"])
        }

    # Evaluate complexity
    missing_criteria = evaluate_complexity(password)
    
    # Check if common
    is_common = password in COMMON_PASSWORDS
    
    # Calculate entropy
    entropy = calculate_entropy(password)
    
    # zxcvbn evaluation
    zxcvbn_result = zxcvbn.zxcvbn(password)
    
    # Compile results
    results = {
        "score": zxcvbn_result["score"],  # 0 to 4
        "feedback": zxcvbn_result["feedback"],
        "entropy": entropy,
        "missing_criteria": missing_criteria,
        "is_common": is_common,
    }
    
    # Generate suggestions based on our logic, appended to zxcvbn suggestions
    custom_suggestions = generate_suggestions(password, missing_criteria)
    if is_common:
        custom_suggestions.insert(0, "This password is very common. You should change it immediately.")
        
    all_suggestions = set(results["feedback"]["suggestions"])
    all_suggestions.update(custom_suggestions)
    results["suggestions"] = list(all_suggestions)
    
    return results

if __name__ == "__main__":
    # Test script locally
    pwd = input("Enter a password to test: ")
    print(analyze_password(pwd))
