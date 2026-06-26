cost=int(input("Enter the cost price: "))
sell=int(input("Enter the selling price:"))
if sell>cost:
    profit=sell-cost
    print("profit:",profit)
else:
    print("No profit!!!")
