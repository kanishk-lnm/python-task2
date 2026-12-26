text=input("Enter a string: ")
count={}
for ch in text:
    if ch in count:
        count[ch]+=1
    else:
        count[ch]=1
for ch,n in count.items():
    print(ch,":",n)