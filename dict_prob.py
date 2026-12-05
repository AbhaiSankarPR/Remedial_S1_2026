number=[1,2,4,5,2,3,2,4,1,5,5,5,5,5,5]
freq={}
for val in number:
    if val in freq:
        freq[val]+=1
    else:
        freq[val]=1
print(freq)

