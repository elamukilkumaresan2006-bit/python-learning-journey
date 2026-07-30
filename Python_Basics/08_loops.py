'''
for i in range (1,11):
    print(i)

for i in range(10,1,-1):
    print(i)

for i in range (2,51,2):
    print(i)

#------------------------------------------------------------------------------------------------------------------------

#sum of n natural numbers

n=int(input())

total=0
for i in range (1,n+1):
    total+=i
print(total)

#---------------------------------------------------------------------------------------------

number=int(input())
count=0
while number >0:
    count+=1
    number //= 10
print(count)

#------------------------------------------------------------------------------------------------------------------------

num=int(input())
rev=0
while num>0:
    dig=num%10
    rev=rev*10+dig
    num//=10
print(rev)

#------------------------------------------------------------------------------------------------------------------------

number=int(input())
total=0
while number>0:
    total+=number%10
    number//=10
print(total)

#-------------------------------------------------------------------------------

num=int(input())
temp=num
rev=0

while temp>0:
    dig=temp%10
    rev=rev*10+dig
    temp//=10
if num ==rev:
    print("palindrome")
else:
    print("not a palindrome")

#------------------------------------------------------------------------------

num=int(input())
temp=num
total=0

while temp>0:
    dig=temp%10
    total+=dig**3
    temp//=10
if total==num:
    print("armstrong")
else:
    print("not armstrong")

#-------------------------------------------------------------------------------

for i in range(5):
    if i == 2:
        continue
    print(i)
'''
#-----------------------------------------------------------------------------------

n = int(input())

for number in range(2, n + 1):
    is_prime = True

    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print(number)