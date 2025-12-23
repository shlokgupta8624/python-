import random

input1 = input("Enter your choice (snake, water, gun): ").lower()

chose = random.choice(['snake', 'water', 'gun'])
print(f"Computer chose: {chose}")

def game(user, computer):
    if user == computer:
        return "It's a tie!"
    if user == 'snake':
        if computer == 'water':
            return "You win! Snake drinks water."
        else:
            return "You lose! Gun shoots snake."
    if user == 'water':
        if computer == 'gun':
            return "You win! Water douses gun."
        else:
            return "You lose! Snake drinks water."
    if user == 'gun':
        if computer == 'snake':
            return "You win! Gun shoots snake."
        else:
            return "You lose! Water douses gun."
    return "Invalid choice! Please choose snake, water, or gun."

# Call the function and print the result
result = game(input1, chose)
print(result)
