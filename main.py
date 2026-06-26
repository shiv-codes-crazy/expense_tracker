#Expense Tracker Project

Expenses = []  
print("Welcome to Expense Tracker! You spent again??")

while True:
    print("=== CHOICES ===")
    print(" a. Add Expenses")
    print(" b. View Expenses")
    print(" c. View Total Spending")
    print(" d. Exit")
    
    choice = input("Enter your Choice:")    

# USER CHOSE OPTION a:

    if choice == "a":
        date = input("Enter the date:").strip().lower()
        category = input("Enter type of expense:").strip().lower()
        remarks = input("Description? :").strip().lower()
        worth = input('Was it worth it? :').strip().lower()
        amount = float(input("Enter your spending amount today:"))

        expense = {
            "date" : date,
            "category" : category,
            "remarks" : remarks,
            "worth" : worth,
            "amount" : amount,
            }

        Expenses.append(expense)
        print(" \n Expense is added to your Spendings!")
        
# USER CHOSE OPTION b:

    elif choice == 'b':
        if (len(Expenses) == 0):
            print("GO Spend some money, Where will you take all this?!")
        else:
            print("===Your Total Expenses===")
            count = 1
            for each_expense1 in Expenses:
                print(f"Expense {count} : Date :{each_expense1['date']} , Category :{each_expense1['category']} , Description :{each_expense1['remarks']} , Worth it? : {each_expense1['worth']} , Amount :{each_expense1['amount']}" , end='\n')
                count += 1

# USER CHOSE OPTION c: 
    elif choice == 'c':
        total = 0
        for each_expense2 in Expenses:
            total = total + each_expense2['amount'].sum()
        
        print(f"Total Spending: {total}")

#USER CHOSE OPTION d:
    elif choice == 'd':
        print("You Chose to exit the Tracker!")
        re_enter = input(f"Do you want to re-enter? {str('yes/no :')}").strip().lower()
        if re_enter == 'yes':
            continue
        else:
            print("Thanks for coming today! Dont forget to track your expenses tomorrow :)")
            break
    else:
        print("Invalid Choice! Kindly Re-enter the choice.")

