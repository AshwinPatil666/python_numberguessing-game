import random
print ("Welcome to number guessing game ")
randm = random.randint(0,100)


a=0
attempt =0
while (randm != a):
    a = int (input('Enter the number between (0 to 100 ):'))
    attempt += 1
    
    if (a <randm):
        print("  Too low ! try again " )
    elif (a > randm):  
        print (" Too high ! try again " )
    else:
        print (f"5 🎉 Congratulation ! You found the  Perfect match  in  {attempt} tries." )
       
print ("Game over !") 





