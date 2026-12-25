#exercise 9
x = 8

print(x > 8) #False
print(x >= 8) #True
print(x != 8) #False
print(x % 4 == 0) #True
print(x / 2 == 4) #True
print(x == "8") #False
print("Tbilisi" == "tbilisi") #False



#exercise 10
battery = 100

if battery > 20:
    print("You are fine")
else:
    print("Charge your phone")


#exercise 11

speed = 130

#first version: 

# if speed > 60:
#     print("Too fast. Fine: 50 lari")
# elif speed > 100:
#     print("Much too fast. Fine: 150 lari")
# else:
#     print("Good speed")

#problem : both conditions are true , because 130 is more then 60 and more than 100 at the same time,so both examination are true, but the first one is just faster, so second one doesnt even get checked

# "fine 150 lari" will never be printed

#fixed version :
if 60 < speed <= 100:  #this line was edited to fix the problem
    print("Too fast. Fine: 50 lari")
elif speed > 100:
    print("Much too fast. Fine: 150 lari") 
else:
    print("Good speed")

#Now the first condition will only be true if speed is between 60 and 100


#exercise 12

#program 1
number = 12

if number % 2 == 0:       
    print("It divides by 2") 
if number % 3 == 0:
    print("It divides by 3")   # both will print becouse of seperated ifs

#program 2

number = 12

if number % 2 == 0:
    print("It divides by 2") #only this line will print becouse this condishion is already true , so second wount get checked
elif number % 3 == 0:   
    print("It divides by 3")  

# "I use a second if when ..., and I use elif when ..."  i use second if mostly when i need to cheak two unconnected things, and i use elif when i need two controll many outcomes at the same time 