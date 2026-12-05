# n=int(input("Enter number :"))
# sumeven=0
# sumodd=0
# for i in range(1,n+1):
#     if i%2==0:
#         sumevn+=i
#     else:
#         sumodd+=i
# print("Sum of even numbers:",sumeven)
# print("Sum of odd numbers:",sumodd)
n=int(input("Enter number :"))
sum=0
for i in range(1,n+1):
    if i%2!=0:
        sum+=i
print("Sum of odd numbers:",sum)