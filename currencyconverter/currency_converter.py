#currency converter
print("checking your money in Indian Rupess")
print('''$= U.S Dollar
         W= Korean Won
         E= Euro
         p= Sterling Pound''')

sym=input("enter currency symbol $ w p e = ").lower()
val=float(input("enter value="))
if sym=="$":
    print("value in INR is ₹", val*95.68)
elif sym=="w":
    print("value in INR is ₹", val*0.069)
elif sym=="e":
    print("value in INR is ₹", val*111.76)
elif sym=="p":
    print("value in INR is ₹", val*130.52)
else:
     print("unrecognised currency!")
print("Currency exchange rate is as per date 24/8/26")

