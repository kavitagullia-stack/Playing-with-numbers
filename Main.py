number=input("Enter your number")
reversednumber=0
temporary=int(number)
while temporary>0:
    digit=temporary%10
    reversednumber=reversednumber*10+digit
    temporary=temporary//10
if reversednumber==int(number):
    print(f"{number} is a palindrone number")
else :
    print(f"{number} is not palindrone number")

