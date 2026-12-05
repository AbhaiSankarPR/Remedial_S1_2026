# listval=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]
# search=int(input("Enter number:"))
# found=1
# count=0
# for i in listval:
#     count+=1
#     if i==search:
#         print("Number is present in the list at position")
#         found=0
#         break

# if found==1:
#     print("Number is not present in the list")
listval=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]
search=int(input("Enter number:"))
found=1
for i,val in enumerate(listval):
    if val==search:
        print("Number is present in the list at position:",i)
        found=0
        break

if found==1:
    print("Number is not present in the list")