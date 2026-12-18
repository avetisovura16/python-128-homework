import random

while True:
    secret_number = random.randint(1, 20)
    attempts = 0

    print("i guessed a number from 1-20!")

    while True:
        guess = int(input("your number: "))
        attempts += 1


        

        if guess < secret_number:
            print("too low, attempts left", 5-attempts)
        elif guess > secret_number:
            print("too high, attempts left", 5-attempts)
        else:
            print(f"correct , you guessed it in {attempts} attempts.")
            break

        

    #new block
        if attempts==5:
            print("no attempts left, the number was", secret_number)

    print("--------------------------------------------------------------------------")
    print("want to play again?(yes/no)")
    answer = input()

    if answer=="yes": 
        print("--------------------------------------------------------------------------")
        print("playing again!")
    else: 
        break





    