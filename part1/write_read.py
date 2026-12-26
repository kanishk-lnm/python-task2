with open("note.txt","w") as f:
    f.write("Hello, this is my first file")
with open("note.txt","r") as f:
    print(f.read())