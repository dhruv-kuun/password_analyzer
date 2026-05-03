import pytest
from lib.criteria import evaluate_complexity
from lib.suggestions import generate_suggestions
from analyzer import analyze_password, calculate_entropy

def test_evaluate_complexity():
    # Weak password
    missing = evaluate_complexity("weak")
    assert "length (< 8 characters)" in missing
    assert "uppercase letters" in missing
    assert "numbers" in missing
    assert "special characters" in missing

    # Strong password
    missing = evaluate_complexity("StrongP@ssw0rd")
    assert len(missing) == 0

def test_calculate_entropy():
    # Entropy of empty string
    assert calculate_entropy("") == 0
    # Entropy of simple lowercase string
    # Length 4, charset 26. Entropy = 4 * log2(26) = 4 * 4.7 = 18.8
    ent = calculate_entropy("test")
    assert ent > 18.0 and ent < 19.0

def test_analyze_password_common():
    # "password" is in our common_pwds.txt
    res = analyze_password("password")
    assert res["is_common"] is True
    assert res["score"] == 0

def test_analyze_password_strong():
    res = analyze_password("Th1sIs@V3ryStr0ngP@ss!")
    assert res["is_common"] is False
    assert len(res["missing_criteria"]) == 0
    assert res["score"] >= 3
