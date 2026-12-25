hours = round(float(input("how many hours did you stay: ")))
cost = 0

if hours > 1:
    cost = hours - 1 
    cost = cost * 2 

if hours == 1 or hours <= 0:
    print("you dont need to pay anything")
elif hours > 1:
    print("you need to pay", cost, "lari")