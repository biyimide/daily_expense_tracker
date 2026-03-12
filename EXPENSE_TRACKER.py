Expenses=[]

while True:

    item=input ("Enter expense name (or type \"done\"):")
    
    if item == "done":
        break

    Amount=float(input("Enter Amount spent"))

    Expenses.append(Amount)

Total=sum(Expenses)

print("You have spent a total of",Total)