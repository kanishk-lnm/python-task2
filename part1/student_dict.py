student={}
student["name"]=input("Enter name: ")
student["roll_no"]=input("Enter roll number: ")
student["marks"]=float(input("Enter marks: "))
for key,value in student.items():
    print(key,":",value)