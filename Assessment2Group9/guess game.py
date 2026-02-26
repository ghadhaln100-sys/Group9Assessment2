winning_number = 1000
attempts = 0
max_attempts = 3
while attempts < max_attempts:
    guess = int(input('Guess a number: '))
    attempts += 1
    if guess == winning_number:
        print('Won')
        break
    else:
        if attempts < max_attempts:
            print('Wrong..! Try again')
        else:
            print('Wrong..! Times up')