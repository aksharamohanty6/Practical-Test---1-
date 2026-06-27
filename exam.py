while True:
    print("welcome to The Bill Splitter Aap!")
    bill_amount = float(input("Enter the total bill amount: "))
    num_people = int(input("Enter the number of people: "))
    tip_percentage = float(input("Enter the tip percentage (0/5/10/15/20): "))
    
    print(f"Tip Amount: {bill_amount * (tip_percentage / 100):.2f}")
    print("Total Bill (with tip): {:.2f}".format(bill_amount + (bill_amount * (tip_percentage / 100))))
    print("Each person should pay: {:.2f}".format((bill_amount + (bill_amount * (tip_percentage / 100))) / num_people))

    print("Would you like to calculate another bill? (yes/no):")
    another_bill = input().lower()
    if another_bill != "yes" and another_bill != "y":
        break