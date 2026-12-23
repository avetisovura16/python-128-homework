ride_km = int(input("how many km the ride is: "))

if ride_km <= 0:
    print("please enter positive number")
    

ride_leftover = 0
bonus_payment = 0


if 0 < ride_km <= 2 :
    print("you need to pay 3 lari")

if ride_km > 2 :
    ride_leftover = ride_km - 2
    bonus_payment = ride_leftover * 1.5
    print("you need to pay", 3 + bonus_payment ,"lari" )
    
    
    
