#13. Leap year check: a year is a leap year if it is divisible by 4 and not by 100,
#  or if it is divisible by 400. Test it on 2000, 1900, 2024 and 2026.

year = int(input("Enter a year: "))

if(year <= 0):
    print("Invalid input")
elif(year % 400 == 0):
    print("Year",year,"is a leap year")
elif(year % 100 == 0):
    print("Year",year,"is not a leap year")
elif(year % 4 == 0):
    print("Year",year,"is a leap year")
else:
    print("It's not a leap year")