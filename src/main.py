# Imports
import random, os, time, secrets, json


# Define the character sets
lowercase_letters = "abcdefghijklmnopqrstuvwxyz"
uppercase_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
special_characters = "!@#$%^&*()-_=+[]{}|;:,.<>?/"
all_chars = lowercase_letters + uppercase_letters + digits + special_characters





# Function

def signature(): # Display a signature banner when the program starts
    print(r"""
 __  __                         __  __                       
|  \/  | __ _ _ __ ___ ___  ___|  \/  | ___  _ __   ___  __ _ 
| |\/| |/ _` | '__/ __/ _ \/ __| |\/| |/ _ \| '_ \ / _ \/ _` |
| |  | | (_| | | | (_| (_) \__ \ |  | | (_) | | | |  __/ (_| |
|_|  |_|\__,_|_|  \___\___/|___/_|  |_|\___/|_| |_|\___|\__,_|

                    Marcos Monea
""")
    

def generate_password(length): # Generate a password of the specified length
    password = [ # Ensure at least one character from each category
        secrets.choice(lowercase_letters),
        secrets.choice(uppercase_letters),
        secrets.choice(digits),
        secrets.choice(special_characters)
    ]

    for _ in range(length - 4): # Gerenate the remaining characters randomly from the combined set
        password.append(secrets.choice(all_chars))

    secrets.SystemRandom().shuffle(password) # Shuffle the list to avoid predictable patterns

    return ''.join(password) # Convert the list to a string and return it


def clear(): # Clear the console screen
    os.system('cls' if os.name == 'nt' else 'clear') 


def main(): # Main function to run the password generator
    clear()
    signature() # Display the signature banner
    print("Welcome to the Password Generator!")
    while True: 
        try: # Get the desired password length from the user and validate it
            length = int(input("Enter the desired password length (minimum 4 characters): "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            time.sleep(2)
            clear()
            continue

        if length < 4: # Ensure the password length is at least 4 characters to include all character types
            print("Password length must be at least 4 characters. Please try again.")
            time.sleep(2)
            clear()
        else:
            break

    password = generate_password(length) # Generate the password and display it to the user

    print(f"Your password is: {password}") 

    return password


def save_password(password): # Save the generated password to a JSON file with a user-defined name

    name_password = input("Enter a name for this password: ") # Get a name for the password from the user

    try:
        with open("passwords.json", "r") as file: # Load existing passwords from the JSON file
            data = json.load(file)
    except FileNotFoundError: # If the file doesn't exist, start with an empty dictionary
        data = {}


    data[name_password] = password

    with open("passwords.json", "w") as file: # Save the updated passwords back to the JSON file
        json.dump(data, file, indent=4)

    print(f"Password \"{password}\" saved to passwords.json")





# Run the main function and handle the user's choice to save the password
if __name__ == "__main__":
    password = main()
    choice = input("\n\n\nDo you want to save this password? (y/n): ").strip().lower()
    if choice == 'y':
        save_password(password)
    else:
        print("Password not saved.")