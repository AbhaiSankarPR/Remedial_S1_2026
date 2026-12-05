n = int(input("Enter a number: "))
number = []
sum = 0

for i in range(n):
    a = int(input("Enter number: "))
    number.append(a)
for i in number:
    if i%2==0:
        sum = sum+i
    else:
        continue
print("Sum of even numbers:", sum)