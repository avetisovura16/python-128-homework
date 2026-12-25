amount = round(float(input("amount in lari: ")))


lari50 = 0
lari20 = 0
lari10 = 0
lari5 = 0
coin2 = 0
coin1  = 0

while amount >= 50:
    amount = amount - 50  
    lari50 = lari50 + 1   

while amount >= 20:
    amount = amount - 20 
    lari20 = lari20 + 1   

while amount >= 10:
    amount = amount - 10 
    lari10 = lari10 + 1  

while amount >= 5:
    amount = amount - 5
    lari5 = lari5 + 1  

while amount >= 2:
    amount = amount - 2
    coin2 = coin2 + 1  

while amount >= 1:
    amount = amount - 1
    coin1 = coin1 + 1  

print(lari50, "of 50 lari", ",", lari20, "of 20 lari", ",", lari10, "of 10 lari", ",", lari5, "of 5 lari", ",", coin2, "of 2 lari", ",", coin1, "of 1 lari")