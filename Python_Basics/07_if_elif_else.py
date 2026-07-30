'''
num=int(input("enter a number"))

if num<0:
    print("negative")
elif num>0:
    print("positive")
else:
    print("zero")

#------------------------------------------------------------------------------------------------------------------------

age=int(input("enter ur age:"))

if age >= 18:
    print("ur are eligible to vote")
elif age<18:
    print("ur are not eligible to vote")
else:
    print("invalid age")

#------------------------------------------------------------------------------------------------------------------------

num=int(input("enter a number:"))

if num%2==0:
    print("even")
else:
    print("odd")


#------------------------------------------------------------------------------------------------------------------------

a=int(input())
b=int(input())
c=int(input())

if a>=b and a>=c:
    print(a)
elif b>=c and b>=a:
    print(c)
else:
    print(c)

#------------------------------------------------------------------------------------------------------------------------

year=int(input("enter a year:"))
if(year%400==0) or (year%4==0 and year %100 !=0):
    print("leap year")
else:
    print("not a leap year")

#------------------------------------------------------------------------------------------------------------------------

mark=int(input("enter ur mark:"))

if mark>=90:
    print("A")
elif mark>=80:
    print("B")
elif mark>=70:
    print("C")
elif mark>=60:
    print("D")
else:
    print("F")

#------------------------------------------------------------------------------------------------------------------------

ch = input()

if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")
    '''
#------------------------------------------------------------------------------------------------------------------------

a = float(input())
operator = input()
b = float(input())

if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    print(a / b)
else:
    print("Invalid Operator")