import re

def check_password_strength(password):
    # Initialize strength score
    strength = 0
    feedback = []
    
    # Length check
    if len(password) >= 12:
        strength += 3
        feedback.append(" Good length (12+ characters)")
    elif len(password) >= 8:
        strength += 2
        feedback.append(" Moderate length (8-11 characters)")
    else:
        feedback.append(" Too short (minimum 8 characters recommended)")
    
    # Check for uppercase letters
    if re.search(r'[A-Z]', password):
        strength += 1
        feedback.append(" Contains uppercase letters")
    else:
        feedback.append(" Missing uppercase letters")
    
    # Check for lowercase letters
    if re.search(r'[a-z]', password):
        strength += 1
        feedback.append(" Contains lowercase letters")
    else:
        feedback.append(" Missing lowercase letters")
    
    # Check for numbers
    if re.search(r'[0-9]', password):
        strength += 1
        feedback.append(" Contains numbers")
    else:
        feedback.append(" Missing numbers")
    
    # Check for special characters
    if re.search(r'[^A-Za-z0-9]', password):
        strength += 2
        feedback.append("✓ Contains special characters")
    else:
        feedback.append("✗ Missing special characters")
    
    # Check for common patterns (weak passwords)
    common_patterns = [
        'password', '123456', 'qwerty', 'abc123', 
        'letmein', 'welcome', 'admin', '111111'
    ]
    if password.lower() in common_patterns:
        strength = 0
        feedback.append("✗ Common password pattern detected")
    
    # Determine strength level
    if strength >= 8:
        strength_level = "Very Strong"
    elif strength >= 6:
        strength_level = "Strong"
    elif strength >= 4:
        strength_level = "Moderate"
    elif strength >= 2:
        strength_level = "Weak"
    else:
        strength_level = "Very Weak"
    
    return strength_level, feedback

def main():
    print("Password Strength Checker")
    print("-------------------------")
    
    while True:
        password = input("\nEnter a password to check (or 'quit' to exit): ").strip()
        
        if password.lower() == 'quit':
            print("Exiting the program...")
            break
        
        if not password:
            print("Please enter a password.")
            continue
        
        strength_level, feedback = check_password_strength(password)
        
        print(f"\nPassword Strength: {strength_level}")
        print("\nDetailed Feedback:")
        for item in feedback:
            print(f"- {item}")
        
        # Additional suggestions
        print("\nSuggestions:")
        if strength_level in ["Very Weak", "Weak"]:
            print("- Consider making your password longer (12+ characters)")
            print("- Add a mix of uppercase, lowercase, numbers, and special characters")
            print("- Avoid common words or sequential patterns")
        elif strength_level == "Moderate":
            print("- Increase length to at least 12 characters")
            print("- Add special characters if not already present")
            print("- Avoid using personal information")
        elif strength_level == "Strong":
            print("- Your password is good, but could be longer for extra security")
            print("- Consider using a passphrase for easier memorization")
        else:
            print("- Excellent! Consider using a password manager to keep track of your strong passwords")

if __name__ == "__main__":
    main()