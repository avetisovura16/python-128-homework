temperature = float(input("enter your temperature : "))
condition = input("is it raining (yes/no) : ")

if condition == "yes" or temperature <= 0:
    print("wear coat")
elif temperature >= 10:
    print("wear t-shirt")
else:
    print("wear warm clothes")