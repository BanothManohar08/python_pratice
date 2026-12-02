n=int(input())
primes=[]
for num in range(1,n+1):
    c=0
    for i in range(1,num+1):
        if num%i==0:
            c+=1
    if c==2:
        primes.append(num)
print("Prime numbers in the given range are:", primes)