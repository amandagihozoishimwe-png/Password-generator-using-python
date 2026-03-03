import random
import string
def get_user_preferences():
    """Ge password preferences from user"""
    print("\n=====PASSWORD GENERATOR====\n")
    #Get password length
    while True:
        try:
            length=int(input("Enter password length(minimum 4):"))
            if length<4:
                print("Password length must be at least 4. Please try again.")
            else:
                break

        except ValueError:
            print("Please enter a valid number")
    #Get preferencees

    include_numbers=input("Include numbers? (y/n):").lower()=='y'
    include_symbols=input("Include symbols? (y/n):").lower()=='y'
    return length,include_numbers,include_symbols
def generate_password(length, include_numbers, include_symbols):
    """Generate password based on preferences"""
    characters = string.ascii_letters
    
    if include_numbers:
        characters += string.digits
    if include_symbols:
        characters += string.punctuation
    
    # Ensure at least one character from each selected category
    password = []
    
    # Add one character from each selected category
    if include_numbers:
        password.append(random.choice(string.digits))
    if include_symbols:
        password.append(random.choice(string.punctuation))
    
    # Add at least one letter
    password.append(random.choice(string.ascii_letters))
    
    # Fill the rest randomly
    remaining_length = length - len(password)
    password.extend(random.choice(characters) for _ in range(remaining_length))
    
    # Shuffle to avoid predictable patterns
    random.shuffle(password)
    
    return ''.join(password)

def display_password_info(password, length, include_numbers, include_symbols):
    """Display password and its characteristics"""
    print("\n" + "=" * 40)
    print("GENERATED PASSWORD")
    print("=" * 40)
    print(f"Password: {password}")
    print(f"Length: {length} characters")
    print(f"Contains numbers: {'Yes' if include_numbers else 'No'}")
    print(f"Contains symbols: {'Yes' if include_symbols else 'No'}")
    
    # Simple strength indicator
    strength = "Weak"
    if len(password) >= 12:
        if include_numbers and include_symbols:
            strength = "Very Strong"
        elif include_numbers or include_symbols:
            strength = "Strong"
    elif len(password) >= 8:
        if include_numbers or include_symbols:
            strength = "Medium"
    
    print(f"Strength: {strength}")

def main():
    """Main program loop"""
    while True:
        # Get user preferences
        length, include_numbers, include_symbols = get_user_preferences()
        
        # Generate and display password
        password = generate_password(length, include_numbers, include_symbols)
        display_password_info(password, length, include_numbers, include_symbols)
        
        # Ask if user wants another password
        another = input("\nGenerate another password? (y/n): ").lower()
        if another != 'y':
            print("\nThanks for using Password Generator! Goodbye!")
            break

# Run the program
if __name__ == "__main__":
    main()
