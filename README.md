# 🔐 Password Strength Analyzer

A robust, Python-based utility that evaluates the strength, complexity, and uniqueness of user-entered passwords. Built with a sleek UI using Streamlit, this tool provides real-time feedback, calculates Shannon entropy, and offers smart suggestions to help users create stronger, more secure passwords.

## ✨ Key Features

- **Complexity Checking:** Evaluates passwords against standard rules (minimum length, uppercase, lowercase, numbers, and special characters).
- **Advanced Strength Analysis:** Integrates the industry-standard `zxcvbn` library to accurately estimate password cracking time and provide a strength score (0 to 4).
- **Entropy Calculation:** Calculates the Shannon entropy (in bits) to determine how easily guessable the password is based on its length and character set.
- **Common Password Detection:** Cross-references the entered password against a database of commonly used passwords to prevent reuse of vulnerable credentials.
- **Smart Suggestions:** Provides actionable, specific advice on how to improve weak passwords (e.g., suggesting a multi-word passphrase or appending missing character types).

## 🛠️ Technologies Used

- **Python 3**
- **Streamlit** (for the interactive web UI)
- **zxcvbn** (for advanced password strength estimation)
- **Pytest** (for unit testing)

## 📁 Project Structure

```text
password_analyzer/
├── analyzer.py            # Main logic (entropy, length, complexity)
├── app.py                 # Streamlit UI
├── data/
│   └── common_pwds.txt    # List of common passwords to check against
├── lib/
│   ├── __init__.py
│   ├── criteria.py        # Rules for what makes a "strong" password
│   └── suggestions.py     # Logic for generating better alternatives
├── requirements.txt       # Project dependencies
└── tests/
    └── test_strength.py   # Test cases for various password types
```

## 🚀 Getting Started

### Prerequisites
Make sure you have Python installed on your system.

### Installation

1. **Clone the repository** (or download the files):
   ```bash
   git clone https://github.com/yourusername/password_analyzer.git
   cd password_analyzer
   ```

2. **Create a virtual environment:**
   ```bash
   # On Windows:
   python -m venv venv
   
   # On macOS/Linux:
   python3 -m venv venv
   ```

3. **Activate the virtual environment:**
   ```bash
   # On Windows (Command Prompt):
   venv\Scripts\activate
   
   # On Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # (If you get an execution policy error in PowerShell, run: Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass)
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

4. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

To run the application, ensure your virtual environment is activated, and run the following command:

```bash
streamlit run app.py
```

This will start a local server and automatically open the application in your default web browser (usually accessible at `http://localhost:8501`).

## 🧪 Testing

The project uses `pytest` for unit testing. To run the tests, simply execute:
```bash
pytest
```
This will run the test cases located in the `tests/test_strength.py` file to verify the core logic.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📝 License
This project is open-source and available under the [MIT License](LICENSE).
