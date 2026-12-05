amount=int(input("Enter amount:"))
n500=amount//500
amount=amount%500
n100=amount//100
amount=amount%100
n50=amount//50
amount=amount%50
n10=amount//10
amount=amount%10
print("500:",n500)
print("100:",n100)
print("50:",n50)
print("10:",n10)