name=input("Enter name: ")
while True:
    try:
        marks=float(input("Enter marks: "))
        break
    except ValueError:
        print("Please enter a number")
with open("marks.txt","w") as f:
    f.write(name+","+str(marks))
try:
    with open("marks.txt","r") as f:
        data=f.read()
    if data=="":
        print("File is empty")
    else:
        print("Saved data:",data)
except FileNotFoundError:
    print("File not found")