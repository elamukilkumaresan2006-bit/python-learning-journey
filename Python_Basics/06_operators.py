'''
a=20
b=5
print("sum:",a+b)
print("difference:",a-b)
print("product:",a*b)
print("quotient:",a/b)

#------------------------------------------------------------------------------------------------------------------------

a=int(input())
b=int(input())

print(a/b)
print(a//b)
print(a%b)

#------------------------------------------------------------------------------------------------------------------------

seconds=int(input())

minutes=seconds//60
remaining=seconds%60

print(minutes , "minutes", remaining, "seconds")

#------------------------------------------------------------------------------------------------------------------------

from numpy import number


days=int(input())
weeks=days//7
remaining_days=days%7
print(weeks , "weeks", remaining_days,"days")

#------------------------------------------------------------------------------------------------------------------------

number=int(input())
last=number%10
first=number//10
reverse=last*10+first
print("reverse of number is:", reverse)
'''
#------------------------------------------------------------------------------------------------------------------------

a = int(input())
b = int(input())

a = a + b
b = a - b
a = a - b

print(a)
print(b)

#------------------------------------------------------------------------------------------------------------------------

number = int(input())

first = number // 1000
second = (number // 100) % 10
third = (number // 10) % 10
fourth = number % 10

print("First:", first)
print("Second:", second)
print("Third:", third)
print("Fourth:", fourth)

'''first = 4837 // 1000 = 4
second = (4837 // 100) % 10
4837 // 100 = 48
48 % 10 = 8
third = (4837 // 10) % 10
4837 // 10 = 483
483 % 10 = 3
fourth = 4837 % 10 = 7'''