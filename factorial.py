# a=int(input("Enter the number:"))
# fact=1
# for i in range(1,a+1):
#     fact=fact*i
# print("fact:",fact)

# a=int(input("Enter the number:"))
# fact=1
# for i in range(a,0,-1):
#     fact=fact*i
# print("fact:",fact)

def factorial(n):
    if n==1 or n==0:
        return 1
    else:
        f=n*factorial(n-1)
        return f


ans=factorial(10)
print(ans)