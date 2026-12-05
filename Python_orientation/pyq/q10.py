str="hello i am Abhai"
print(str)
print(str.lower())
words=str.split()
print(words)
print(len(words))
count=0
for ch in str:
    if ch in "aeiouAEIOU":
        print(ch)
        count+=1
print("Total vowels:",count)
        
