n=int(input("enter a number"))
temp=n
sum=0
power=len(str(n))
while n>0:
    digit=n%10
    sum= sum+digit**power
    n//=10
if sum==temp:
    print("Armstrong Number")
else:
    print("Not Armstrong")