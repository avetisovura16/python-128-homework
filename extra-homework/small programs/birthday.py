name = input("what is your name: ")
age = int(input("what year were you born: "))

result = 2030 - age
print(name, "turns", result, "in 2030")



#error :

#Exception has occurred: ValueError
# invalid literal for int() with base 10: 'iuri'
#   File "C:\Users\User\Desktop\folder\kurs4\extra-homework\birthday.py", line 2, in <module>
#     age = int(input("what year were you born: "))
# ValueError: invalid literal for int() with base 10: 'iuri'
