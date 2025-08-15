"""1.REVERSE FUNCTIONS:"""
    
"""def my_function(x):
  return x[::-1]
mytxt = my_function("I wonder how this text looks like backwards")
print(mytxt)"""


"""2.STRING IS A PALINDROME:"""
    
"""s = "malayalam"  
i,j = 0, len(s) - 1  
is_palindrome = True  
while i < j:
    if s[i] != s[j]:  
        is_palindrome = False
        break
    i += 1
    j -= 1
if is_palindrome:
    print("Yes") 
else:
    print("No")"""


"""3.VOWELS & CONSONANTS OF A STRING:"""

"""s = "Python Programming"
vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}
c = sum(1 for ch in s if ch in vowels)
print("Number of vowels:", c)"""


"""4.REMOVE ALL SPACES FROM A STRING:"""
    
"""s = "Python is fun"
s = s.replace(" ", "")
print(s)"""


"""5.COUNT THE FREQUENCY OF EACH CHARACTER OF A STRING:"""
    
"""s = "world of world"
freq = {}
for c in s:
    if c in freq:
        freq[c] += 1
    else:
        freq[c] = 1
        print(freq)"""

"""6.PRIME OR NOT:"""

"""def is_prime(n):
    if n<=1:
        print(f"{n}is a prime number")
        return
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            print(f"{n}is not a prime number")
n=int(input("Enter a number:"))
is_prime(n)"""

"""7.FACTORIAL NUMBER:"""

"""def factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
        print(f"factorial of {n} is {result}")
n=int(input("Enter a number:"))
factorial(n)"""


"""8.FIBONACCI SERIES UP TO N TERMS:"""

"""def fibonacci_up_to_n(n):
    a,b=0,1
    while a<=n:
        print(a,end="")
        a,b=b,a+b
n=int(input("Enter a number N:"))
fibonacci_up_to_n(n)"""


"""9.SUM OF DIGITS OF A GIVEN NUUMBER:"""

"""n = 12345
sum = 0
while n > 0:
    sum += n % 10  
    n //= 10       
print(sum)"""


"""10.REVERSE THE DIGITS OF A GIVEN NUMBER:"""

"""n1 = 1234
rev_num = int(str(n1)[::-1])
print(n1)
print(rev_num)"""
      




