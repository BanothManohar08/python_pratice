n=int(input("Enter a number: "))
m=int(input("Enter another number: "))
x=int(input("Enter a third number: "))
y=int(input("Enter a fourth number: "))
for t in range(n):
    for u in range(n,m+1):
        print("table")
        for v in range(x,y+1):
            print(f"{u} * {v} = {u*v}")