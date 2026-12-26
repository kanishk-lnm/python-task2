marks=[]
for i in range(1,6):
    m=float(input("Enter marks "+str(i)+": "))
    marks.append(m)
print("Total:",sum(marks))
print("Average:",sum(marks)/len(marks))
print("Highest:",max(marks))
print("Lowest:",min(marks))