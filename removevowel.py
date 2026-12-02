s=input("enter the string")
vowels="aeiouAEIOU"
for char in s:
    if char in vowels:
        s=s.replace(char,"")
print("string after removing vowels:",s)