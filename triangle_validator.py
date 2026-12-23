#16. Take three side lengths and print whether they can form a triangle 
#(the sum of any two sides must be greater than the third).

a = float(input("Enter a 1-side of triangel: "))
b = float(input("Enter a 2-side of triangel: "))
c = float(input("Enter a 3-side of triangel: "))

if(a <=0 or b<=0 or c<=0):
   print("Invalid input")
elif(a+b > c and a+c > b and b+c >a):
    print("It forms Triangle")
else:
    print("It dose not fors a triangle")