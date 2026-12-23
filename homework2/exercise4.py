number = int(input('enter a number: '))
leftover = number % 2
if leftover > 0:
    print(number, "is odd" )
else: 
    print(number, "is even")
