number=int(input("Enter first number"))
number1=int(input("Enter second number"))
factor1=[]
factor2=[]
for i in range(1,number+1):
    if number%i==0:
        factor1.append(i)
for i in range(1,number1+1):
    if number1%i==0:
        factor2.append(i)
print(factor1)
print(factor2)
common=[]
for i in factor1:
    for j in factor2:
        if i ==j and i not in common :
            common.append(i)
print(common)
gcd=common[0]
for i in common:
    if i>gcd:
        gcd=i
print(f"gcd of {number1} and {number} is {gcd}")
