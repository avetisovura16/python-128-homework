order = round(float(input("how much is your order: ")))


if order <= 0:
   print("please enter valid price")
else:
    total = 0
    delivery = 0


    if order <= 30 : 
        print("delivery is 7 lari")
        total = order + 7
        delivery = 7
    if 30 < order <= 59:
        print("delivery is 4 lari")
        total = order + 4
        delivery = 4
    if order >= 60:
        print("free delivery")
        total = order
        delivery = 0


    promocode = input("do you have a promocode (yes/no): ").lower()
    if promocode == "yes":
        print("total = ", order - 5 + delivery , "lari")
    else:
        print("total = ", total , "lari")