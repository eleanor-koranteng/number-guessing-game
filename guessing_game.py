import random

def play_game():
        while True:
            difficulty = input('Choose difficulty level (easy/ medium/ hard): ').lower()
            print(f'You chose {difficulty} mode!')
            if difficulty == 'easy':
                max_number = 10
                max_attempts = 5
                break
            elif difficulty == 'medium':
                max_number = 50
                max_attempts = 7
                break
            elif difficulty == 'hard':
                max_number = 100
                max_attempts = 10
                break
            else:
                print('Invalid choice. Please type; easy, medium, or hard.')

        secret = random.randint(1, max_number)
        attempts = 0

        while True:
            try:
                guess = int(input(f'Enter a guess (1-{max_number}): '))
            except ValueError:
                print('Numbers only!')
                continue

            if guess < 1 or guess > max_number:
                print(f'Guess must be between 1 and {max_number}.')
                continue
            
            attempts += 1
            
            if guess == secret:
                print('Correct')
                print('Attempts used:', attempts)
                return
            
            print(f'Attempts left: {max_attempts - attempts}')
            
            if attempts >= max_attempts:
                print('Game Over')
                print('The number was: ', secret)
                return
            elif guess < secret:
                print('Too low')
            else:
                print('Too high')

while True:
    print('\n=== Number Guessing Game ===')
    play_game()
    
    play_again = input('Play again? (y/n): ').lower()
    if play_again != 'y':
        print('Goodbye.')
        break
