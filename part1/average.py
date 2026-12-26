def average(marks):
    if len(marks)==0:
        return 0
    return sum(marks)/len(marks)
marks=[]
for i in range(1,6):
    marks.append(float(input("Enter marks "+str(i)+": ")))
print("Average:",average(marks))