    #Defining the function
def check_password(password): #Defining the function check_password that takes a password as input
    score = 0 #Initial score points for password
    feedback = [] #empty list for now but we will add messages when the password is missing something

        #Check for password length
    if len(password) >= 14: #len(password) counts the characaters
            score += 2
    elif len(password) >= 10:
            score += 1 #score += is basically score = score + 1
    else:
            #feedback.append(...) adds new item to the end of the list
            feedback.append("Error: Password is too short. Your password must be at least 10 characters long (14+ is better).")

        #Check for character types
    if any(letter.islower() for letter in password):
            score += 1
    else: 
            feedback.append("Error: Password must contain at least one lowercase letter.")
    if any(letter.isupper() for letter in password):
            score += 1
    else:
            feedback.append("Error: Password must contain at least one uppercase letter.")
    if any(number.isdigit() for number in password):
            score += 1
    else: 
            feedback.append("Error: Password must contain at least one number.")
    if any(not symbol.isalnum() for symbol in password):
            score+= 1
    else:
            feedback.append("Error: Password must contain at least one symbol.")
        
        #Check for common passwords
    common = ["password", "123456", "admin", "Pass@123", "abcd1234", "qwerty123"]
    if password.lower() in common: #converts input to lowercase to prevent changing from lowercase/uppercase with the same common password
            score = 0
            feedback.append("Error: Password is too common.")

        #Calculating score into a rating
    if score >= 6:
            rating = "Strong"
    elif score >= 3:
            rating = "Medium"
    else: 
            rating = "Weak"

    return rating, feedback

    #Running program
while True:
    pw = input("Enter your password (or type 'quit' to exit): ")
    if pw.lower() == "quit":
        break
    rating, feedback = check_password(pw)

    print(f"Strength: {rating}")
    for tip in feedback:
        print("-", tip)
    print()





