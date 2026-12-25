score = 0

question1 = int(input("5 * 5: "))

if question1 == 25:
    print("correct!")
    score = score + 1
else: 
    print("incorrect")

question2 = int(input('"2" * 5: '))

if question2 == 22222:
    print("correct!")
    score = score + 1
else: 
    print("incorrect")

question3 = int(input('"31" * 3: '))

if question3 == 313131:
    print("correct!")
    score = score + 1
else: 
    print("incorrect")

print("Your score:", score , "out of 3")

if score == 1:
    print("Keep practising!")
elif score == 2: 
    print("Well done!")
elif score == 3:
    print("Perfect!")
else:
    print("sorry :(")