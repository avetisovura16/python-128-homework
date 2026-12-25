#exercise 4

print(type(12)) #int
print(type("12")) # str
print(type(False)) #boolean
print(type("False")) #str
print(type(12 / 4)) #float
print(type(12 // 4)) #int
print(type("12" * 2)) # str

#exercise 5
savings = 120
savings = savings - 45 #step 1
savings = savings - 30 #step 2
savings = savings / 2 #step 3

# which type was savings at the start, which type is it at the end, and what changed it?
# answer: savings was an int at the start, and it is a float at the end.

#exercise 6

apples = 5
pears = apples
apples = apples + 3
print(apples, pears) # 8 , 5
pears = pears * 2 
print(apples, pears) # 8 , 10
apples = pears
print(apples, pears) # 10 , 10

#exercise 7
length = 5.5
width = 4
price_per_metre = 18
total_Cost = length * width * price_per_metre
total_room = length * width
print(total_Cost, "lari")
print(total_room, "m2")

length = 6
new_total_Cost = length * width * price_per_metre
new_total_room = length * width
print(new_total_Cost, "lari")
print(new_total_room, "m2")

#exercise 8

#wrong vertion : 
# Price = 15
# 2nd_price = 20       variable cant start with number
# total = price + 2nd_price        "price" must start with big letter (or variable name must start with small letter)
# print("Total:" + total) #there must be a comma after quotes and there is unneeded plus sign

#correct vertion : 

Price = 15 
price2 = 20        # 2_nd_price -> price2
total = Price + price2       # price -> Price 
print("Total:", total) #total 35 

