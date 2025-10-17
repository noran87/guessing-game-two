import random

# Print introduction
print("Think of a number between 0 and 100, and I’ll try to guess it!")

# Starting range for the computer’s guesses
low = 0
high = 100
guesses = 0   # counter for how many guesses the computer makes
user_num = ''   # variable to store the user's response

# Continue guessing until the user says "correct"
while user_num != 'correct':
    
    # Computer makes a random guess within the current range
    comp_guess = random.randint(low,high)
    guesses += 1
    print(f'my guess is:{comp_guess}')
     
    # Ask the user for feedback 
    user_num = input("Is it too high, too low, or correct? ").lower()
    
    # Adjust the guessing range based on the user's feedback      
    if user_num == 'too high':
        high = comp_guess - 1   # guess lower next time
    elif user_num == 'too low':
        low = comp_guess + 1    # guess higher next time
    elif user_num == 'correct':
         print(f"Yay! I guessed your number {comp_guess} in {guesses} tries!")   
    else:
        print("Please type 'too high', 'too low', or 'correct'.")       

              

    
