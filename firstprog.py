"""
a = 10
b = 30
c = a+b
d = a-b
e = a*b
f = a/b
g = a//b
h = a%b
i = 2**2
j = 5
j += 10
k = 10
k -=20
print(c)
print(d)
print(e)
print(f)
print(g)
print(h)
print(i)
print(j)
print(k)


hib 

print(huiuuhuhihiuhuhyguygyguguyghhyuguyghuygyu)

"""
"""
age = input("enter age")
pl = int(age)
print(type(pl))
"""
"""
name = input("enter ur name")
age = int(input("enter ur age"))
print("hello," + name + "! your are ", age, "years old" )"""
"""
t = (1, 2, 3, 4, 5,)
print(*t)
"""
"""
a = 1
b = 2
print(a,b ,end="*")
"""
"""
name = input("enter ur name")
print("Hello",name, sep=",",end="!")
"""
"""
hi = float(input("give pi value"))
print("value of pi:", hi)
"""
"""
a = input()
x, y, z = a.split(" ")
sum = int(x)+int(y)+int(z)
print(sum)
"""
"""
nameage = input("enter name and age: ")
x, y = nameage.split(",")

print("name:",x,"age",y, sep="")"""
"""
x,y = input("enter x and y values:").split(",")
a = int(x)
b = int(y)
print(a>b,a<b,a==b,a!=b)
"""
"""
num1 = int(input())
num2 = int(input())
print(f"sum:{num1+num2}")
"""
"""
radius = int(input())
Areaofcircle = 3.14*radius**2
#print("Area of the circle:", Areaofcircle)
print(f"Area of the circle:{Areaofcircle}")
"""
"""
a = int(input())
b = int(input())
c = int(input())
d = (b**2)-4*a*c
r1 = (-b + (d)**0.5)/2*a
r2 = (-b - (d)**0.5)/2*a

print(f"Roots:({r1},{r2})")
"""
"""
a = int(input())
b = int(input())
temp = a
a = b
b = temp
print(f"after swapping a = {a}, b = {b}")
"""
#10
#20
"""
a = int(input())
b = int(input())
a = a+b
b = a-b
a = a-b
print(f"{a},{b}")
"""
"""

str = "RAMPARINITHA"
print(str[-5])
print(str[2:7:2])
print(str[-5:-2:1])
print(str[2:7])
print(str[::4])
print(str[::-3])
"""

#string = "dcnjchcsluv udvuyd yuwdbhbdjb"
#print(string.upper())
#print(string.strip())
#print(string.replace('d','z'))
#print(string.count('d'))
 
"""
name = "Alice"
age = 20
print("my name is %s and i am %s old" %(name,age))
"""
"""
str = input("enter a string:")
s = str.lower()
print(str.count('a'))
"""
"""
s = input()
s2 = s.lower()
a = s2.count('a')
e = s2.count('e')
i = s2.count('i')
o = s2.count('o')
u = s2.count('u')
print(f"number of vowels:{a+e+i+o+u}")
"""
"""
m = int(input("enter maths marks:"))
s = int(input("enter science marks:"))
e = int(input("enter english marks:"))

total_marks = m + s + e
avg_marks = total_marks/3

percentage = (total_marks/300)*100
grade = ""
if percentage > 90:
    grade = "A"
elif percentage > 80:
    grade = "B"
elif percentage > 70:
    grade = "C"
elif percentage > 60:
    grade = "D"
else: 
    grade = "fail"

print(total_marks)
print(avg_marks)
print(percentage)          
print(grade)        
"""
"""
s1 = input("enter a string ")
print(s1)

s2 = s1[::-1]
print(s2)
if s2 == s1:
    print("is palindrome")
else:
    print("it is not a palindrome")    
    """
"""
a  =input()
num1,num2,num3 = a.split(",")
x = int(num1)
y = int(num2)
z = int(num3)
grade = 0 
if x > y:
    if x > z:
        grade = x
    else:
        grade = z 
if y > x:
    if y > z:
        grade = y
    else:
        grade = z
if z > x:
    if z> y:
        grade = z
    else:
        grade = y    
print(grade)
"""
"""
year = int(input())
leap = False

if year%100 == 0 and year%400 != 0:
    leap = False
elif year%4 == 0:
    leap = True
else:
    leap = False    

print(leap)    
    """
"""
n = int(input())
i = 1
sum = 0
while i<= n:
    sum += i 
    i +=1
print(sum)
"""
"""
n = int(input())
i = 1
while i<=10:
    print(n*i)
    i += 1
"""
"""

a = int(input())
b = int(input())

def add(a,b):
    print(a+b)

add(a,b)  
"""


def area(r=1):
    circlearea = 3.14*r**2
    return circlearea
radius  = 4
a = area(radius)
print(a)