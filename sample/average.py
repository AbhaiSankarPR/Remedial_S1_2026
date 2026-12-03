n = int("input(Enter number)")
sum = 0
# loop from 1 to n
for num in range(1,n+1,1):
    sum = sum+num
average=sum/n
print("Average of ",n,"numbers is: ",average)