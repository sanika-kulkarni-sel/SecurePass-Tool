import string
import secrets
import re

# Step 1: Clipboard Setup
# We use a try-except block so the code doesn't crash if pyperclip isn't installed
try:
    import pyperclip
except ImportError:
    pyperclip = None

# Step 2: The Password Generator
def generate_password(length=16, use_upper=True, use_nums=True, use_syms=True):
    """Generates a cryptographically secure random password."""
    chars = string.ascii_lowercase
    if use_upper: chars += string.ascii_uppercase
    if use_nums:  chars += string.digits
    if use_syms:  chars += string.punctuation

    # secrets.choice is more secure than random.choice
    password = ''.join(secrets.choice(chars) for _ in range(length))
    return password

# Step 3 & 4: Strength Checker & Feedback logic
def check_strength(password):
    score = 0
    feedback = []

    # 1. Length Check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append("Good length, but 12+ characters is much safer.")
    else:
        feedback.append("Too short! Use at least 12 characters.")

    # 2. Character Variety Checks
    if re.search(r"[A-Z]", password): score += 1
    else: feedback.append("Add an uppercase letter (A-Z).")

    if re.search(r"\d", password): score += 1
    else: feedback.append("Add a number (0-9).")

    if re.search(r"[!@#$%^&*]", password): score += 1
    else: feedback.append("Add a symbol like @, #, or $.")

    # 3. Pattern Recognition (The "Pro" addition)
    if password.isalpha() or password.isnumeric():
        score -= 1
        feedback.append("Don't use only letters or only numbers.")

    score = max(1, min(score, 5))
    levels = {1: "Very Weak 🔴", 2: "Weak 🟠", 3: "Fair 🟡", 4: "Strong 🟢", 5: "Excellent 💎"}
    return levels[score], feedback

# Step 5: The CLI Interface
def main():
    print("="*30)
    print("🔒 SECUREPASS TOOL V2.0")
    print("="*30)
    
    while True:
        print("\nMain Menu:")
        print("1. Generate a Secure Password (AI Choice)")
        print("2. Create & Check Your Own Password")
        print("3. Check Strength of an Existing Password")
        print("4. Exit")
        
        choice = input("\nSelection > ")

        # OPTION 1: AUTO-GENERATE
        if choice == '1':
            try:
                length = int(input("Enter desired length: "))
                pwd = generate_password(length)
                print(f"\nGenerated: {pwd}")
                if pyperclip:
                    try:
                        pyperclip.copy(pwd)
                        print("✨ Copied to clipboard!")
                    except:
                        pass
            except ValueError:
                print("❌ Please enter a number.")

        # OPTION 2: THE "CREATE YOUR OWN" FEATURE
        elif choice == '2':
            print("\n--- Create Your Own Password ---")
            print("Tip: Use a mix of uppercase, numbers, and symbols!")
            user_pwd = input("Type your password: ")
            
            # We reuse the strength checker you already built!
            rating, tips = check_strength(user_pwd)
            
            print(f"\nYour Password: {user_pwd}")
            print(f"Strength Rating: {rating}")
            
            if "Excellent" in rating:
                print("✅ Great job! This is a very strong password.")
            else:
                print("❌ Your password could be better. Tips:")
                for tip in tips:
                    print(f" - {tip}")

        # OPTION 3: SIMPLE CHECKER
        elif choice == '3':
            pwd = input("Enter password to analyze: ")
            rating, tips = check_strength(pwd)
            print(f"\nAnalysis: {rating}")
            for tip in tips:
                print(f" - {tip}")

        elif choice == '4':
            print("Stay secure! Goodbye.")
            break
        else:
            print("❌ Invalid option.")
if __name__ == "__main__":
    main()