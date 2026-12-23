bill = float(input("PLease Enter the total bill: "))
tip = float(input("Please enter tip percentage: "))
people = int(input("Enter the number of people: "))

tip_amount = bill * tip /100
total_bill = bill + tip_amount
if(people <= 0 ):
    print("Invalid input")
else:
    each_person = total_bill / people

    print(f"Tip amount: {tip_amount:.2f}")
    print(f"Total bill with tip: {total_bill:.2f}")
    print(f"Each person pays: {each_person:.2f}")