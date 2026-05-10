# 🔒 SecurePass Tool V2.0

A professional-grade cybersecurity utility built in Python. This tool allows users to generate cryptographically secure passwords and analyze the strength of their own passwords using heuristic scoring logic.

---

## 🌟 Key Features
- **Secure Generation:** Uses the `secrets` module for high-entropy randomness (meeting PEP 506 standards).
- **Dual-Mode Logic:** - **AI Generation:** Creates unpredictable passwords based on specified length.
  - **Manual Analysis:** Coaches users on how to improve their own "human-made" passwords.
- **Heuristic Scoring:** A logic engine that evaluates strength (1-5) based on length, casing, numbers, and special symbols.
- **Clipboard Integration:** Seamlessly copies generated passwords to the system clipboard for immediate use.

## 🛠️ Technical Implementation
This project was developed to master several core Python and IT concepts:
1. **Regular Expressions (Regex):** Used the `re` library for pattern matching to detect character types without complex loops.
2. **Cryptographic Randomness:** Leveraged `secrets` over `random` to ensure passwords are safe from algorithmic prediction.
3. **CLI Interface Design:** Created a persistent user menu using `while` loops and conditional branching.
4. **Environment Management:** Utilized Python Virtual Environments (`venv`) to maintain clean dependencies.
5. **Linux System Integration:** Interacted with the OS via `pyperclip` and `xclip`.

## 🚀 How to Run

### 1. Clone the repository

git clone [https://github.com/sanika-kulkarni-sel/SecurePass-Tool.git](https://github.com/sanika-kulkarni-sel/SecurePass-Tool.git)
cd SecurePass-Tool

### 2. Setup Environment

# Create a virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install requirements
pip install pyperclip

### 3. Run the application

python3 password_tool.py

