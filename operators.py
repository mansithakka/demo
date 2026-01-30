1.
a=3
b=5
print("addition:", a+b)
print("multiplication:", a-b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

2.
a = 10
b = 5
quotient = a // b
remainder = a % b
print("Quotient:", quotient)
print("Remainder:", remainder)

3.
num=5
if num%2==0:
    print("Number is even.")
else:
    print("Number is Odd.")

4.
a = 5
b = 10
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

5.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a>b:
   largest = a
else:
   largest = b 

print("Largest number is:", largest)

6.
num = 15
x = 10
y = 20

if x < num < y:
    print(num, "lies between", x, "and", y)
else:
    print(num, "does not lie between", x, "and", y)


7.   
a = 10
print("a =", a)

a += 5
print("a += 5 :", a)

a -= 3
print("a -= 3 :", a)

a *= 2
print("a *= 2 :", a)

a /= 4
print("a /= 4 :", a)

a %= 3
print("a %= 3 :", a)

8.
string = "Mansi"
char = "M"

if char in string:
    print(char, "exists in string")
else:
     print(char, "does not exist in string")

9.
a = [1,2,3]
b = [1,2,3,4]
c = a

v=int("300")
r=int("300")
print("a is b:", a is b)  
print("a is b:", a == b)  
print("a is c:", a is c)
print(id(a))
print(id(b))
print(id(c))
print(id(v))
print(id(r))

#10.line ma lese bhagusaba 
a = 5 + 3 * 2
b = (5 + 3) * 2

print("5 + 3 * 2 =", a)   
print("(5 + 3) * 2 =", b) 

x = 10
y = 5
z = 2
result = x - y + z * 3 ** 2 // 4
print("Result =", result)

11.
a = 10
b = 20

a, b = b, a

print("a =", a, "b =", b)

12.
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a Leap Year")
else:
    print(year, "is Not a Leap Year")

13.
b=3
p=4

result=b**p
print("Power of num is:", result)

14.
a = 5 
b = 3 

print("a & b =", a & b)  
print("a | b =", a | b) 
print("a ^ b =", a ^ b)  
print("~a =", ~a)        
print("a << 1 =", a << 1) 
print("a >> 1 =", a >> 1) 

15.
a = 5
b = 2
c = 3

result = a + b * c - (a ** b) // c
print("Result of expression a + b*c - (a**b)//c =", result)





