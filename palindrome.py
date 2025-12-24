def reverse(n):
    rev=0
    store=n
    while n>0:
        rem=n%10
        rev=rev*10+rem
        n=n//10
    if store==rev:
        return ("palindrome")
    else:
        return ("not a palindrome")
   
n=int(input("enter a number:"))
k=reverse(n)
print(k)