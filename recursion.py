#RECURSION PROBLEMS
#Print numbers from 1 to N using recursion
def recursion(n):
    if n<=0:
        return
    recursion(n-1)
    print(n)
recursion(n=int(input("enter the number:")))


#Print numbers from N to 1 using recursion
def recursion(n):
    if n<=0:
        return
    print(n)
    recursion(n-1)
recursion(int(input("enter a number:")))


#Find the factorial of a number N
def fact(n):
    if n<0:
        print("The number does not exist")
    if n==0:
        return 1
    return n*fact(n-1)
print(fact(int(input("enter a number:"))))


#Print the digits of a number one by one using recursion.
def digits(n):
    if n==0:
        return n
    digit=n%10
    digits(n=n//10)
    print(digit)
digits(int(input("enter a number:")))

#Count the number of digits in a number using recursion.
def count(n):
    if n == 0:
        return 0
    return 1 + count(n // 10)
print(count(10))

#PRINTING Fibonacci series
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
def sub_str(count):
    for i in range(count):
        print(fibonacci(i),end=" ")
sub_str(10)

#To check the given string is palindrome or not
def palindrom(n):
    if len(n)<=1:  
        return True
    if n[0]!=n[-1]:
        return False
    return palindrom(n[1:-1])
print(palindrom("madam"))

def factorial(n):
    if n==0:
        return "input is invalid"
    elif n==1:
        return n
    return n*factorial(n-1)
print(factorial(int(input("enter a number:"))))

def fibonacci(n):
    if n==0:
        return n
    elif n==1:
        return 1
    return fibonacci(n-1)+fibonacci(n-2)
def value(num):
    for i in range(num):
        print(fibonacci(i),end=",")
value(int(input("enter a number:")))

def sum(n):
    if n<=1:
        return n
    return n+sum(n-1)
print(sum(5))

def palindrome(n):
    if len(n)==1:
        return True
    elif n[0]!=n[-1]:
        return False
    return palindrome(n[1:-1])
print(palindrome("srinu"))

def str_reverse(n):
    if len(n)<=1:
        return n
    return str_reverse(n[1:])+n[0]
print(str_reverse("srinu"))













    




















    



