import json

try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)

except FileNotFoundError:
    expenses = []
print("Welcome to Expense Tracker")

while True:
    print("=======MENU=======")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. Exit")
    print("==================")

    choice = int(input("Please Enter Your Choice :"))
    if(choice==1):
        date=input("Enter Date in DD/MM/YY :")
        category=input("Enter Category(Food/Travel/Shopping/Books/others) :")
        description = input("More details :")
    
        amount = float(input("Enter amount: "))
       

        expense={
            "date": date,
            "category": category,
            "description" : description,
            "amount": amount
        }

        expenses.append(expense)
        with open("expenses.json", "w") as file:
          json.dump(expenses, file, indent=4)
        print("\n Expense Added Successfully")



    elif(choice==2):
       if(len(expenses)==0):
           print("No expenses Added")
       else:
           print("======YOUR EXPENSES======")
           count =1
           for each in expenses:
                  print(f"{count}-> {each["date"]},{each["category"]},{each["description"]},{each["amount"]}")
                  count=count+1



    elif(choice==3):
         total =0
         for each in expenses:
             total = total + each["amount"]

         print("\n Total Expenses:",total)    



    elif(choice==4):
        print("======ThankYou======")   
        break 



    else:
        print("Invalid Choice. Try Again")
        



    
    


