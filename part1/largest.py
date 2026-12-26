def largest(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=c:
        return b
    else:
        return c
x=float(input("Enter first number: "))
y=float(input("Enter second number: "))
z=float(input("Enter third number: "))
print("Largest:",largest(x,y,z))