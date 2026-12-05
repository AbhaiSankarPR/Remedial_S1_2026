def check_pin(pin):
    stored_pin = "0471"
    return pin == stored_pin
attempts = 0
for i in range(10000):
    guess = f"{i:04d}" 
    attempts = attempts + 1
    if check_pin(guess):
        print(f"Password is: {guess}")
        print(f"Number of attempts: {attempts}")
        break
    
     # Format the number as a 4-digit string with leading zeros