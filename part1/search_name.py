names=["Aman","Riya","Karan","Neha","Namit"]
name=input("Enter name to search: ")
if name in names:
    print(name,"exists in the list")
else:
    print(name,"does not exist")