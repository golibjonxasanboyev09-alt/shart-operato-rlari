# 1
n = int(input())
if n > 0:
    print("Musbat")
elif n < 0:
    print("Manfiy")
else:
    print("Nol")

# 2
if n == 0:
    print("Nol")
elif n % 2 == 0:
    print("Juft")
else:
    print("Toq")

# 3
a, b, c = map(int, input().split())
print(max(a, b, c))

# 4
print(min(a, b, c))

# 5
if n % 3 == 0 and n % 5 == 0:
    print("Ha")

# 6
if n % 2 == 0 and n % 3 == 0 and n % 7 == 0:
    print("Ha")

# 7
if 100 < n < 1000:
    print("Ha")

# 8
if 10 <= abs(n) <= 99:
    print("Ikki xonali")

# 9
if int(n**0.5)**2 == n:
    print("Kvadrat son")

# 10 (tub son)
is_prime = True
if n < 2:
    is_prime = False
for i in range(2, int(n**0.5)+1):
    if n % i == 0:
        is_prime = False
if is_prime:
    print("Tub")# 11 (kabisa yil)
y = int(input())
if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:
    print("Kabisa")

# 12
t = int(input())
if t < 10:
    print("Sovuq")
elif t < 25:
    print("Iliq")
else:
    print("Issiq")

# 13
b = int(input())
if b >= 90:
    print("A")
elif b >= 80:
    print("B")
elif b >= 70:
    print("C")
elif b >= 60:
    print("D")
else:
    print("F")

# 14
if a + b > c and a + c > b and b + c > a:
    print("Ha")

# 15
if a == b == c:
    print("Teng tomonli")
elif a == b or b == c or a == c:
    print("Teng yonli")
else:
    print("Oddiy")

# 16
ch = input()
if ch.isalpha():
    print("Harf")
elif ch.isdigit():
    print("Raqam")

# 17
if ch.lower() in "aeiou":
    print("Unli")
else:
    print("Undosh")

# 18
s = input()
if s == s[::-1]:
    print("Palindrom")

# 19
x, y = map(int, input().split())
if abs(x - y) > 10:
    print("Katta")

# 20
p = input()
if len(p) >= 8 and any(c in "!@#$%" for c in p):
    print("Yaxshi")
    # 21
print(a + b + c - max(a,b,c) - min(a,b,c))

# 22
if (n % 2 == 0 or n % 3 == 0) and n % 6 != 0:
    print("Ha")

# 23
card = input()
if len(card) == 16 and card.isdigit():
    print("To‘g‘ri")

# 24
login = input()
if login.isalnum():
    print("OK")

# 25 (Fibonacci)
import math
x = 5*n*n+4
y = 5*n*n-4
if int(math.sqrt(x))**2 == x or int(math.sqrt(y))**2 == y:
    print("Fibo")

# 26
count = sum(1 for d in str(n) if int(d)%2==0)
print(count)

# 27
if 10 <= n <= 20 and n % 2 == 0:
    print("Ha")

# 28
h = int(input())
if 6 <= h < 12:
    print("Tong")
elif 12 <= h < 18:
    print("Kun")
elif 18 <= h < 24:
    print("Kech")
else:
    print("Tun")

# 29
if b/a == c/b:
    print("Geometrik")

# 30
if b-a == c-b:
    print("Arifmetik")

    # 31
a,b,c,d = map(int,input().split())
print(max(a,b,c,d))

# 32
a,b = map(int,input().split())
op = input()
if op == '+': print(a+b)
elif op == '-': print(a-b)
elif op == '*': print(a*b)
elif op == '/': print(a/b)

# 33
if op == '/' and b == 0:
    print("Xato")

# 34
p = input()
if (any(c.isupper() for c in p) and 
    any(c.islower() for c in p) and 
    any(c.isdigit() for c in p)):
    print("Strong")

# 35
age = int(input())
gender = input()
if gender == 'M' and 18 <= age <= 27:
    print("Mos")

# 36
ball = int(input())
att = int(input())
if ball > 80 and att > 75:
    print("Stipendiya")

# 37 (Armstrong)
s = str(n)
if sum(int(d)**len(s) for d in s) == n:
    print("Armstrong")

# 38
if a==b!=c or a==c!=b or b==c!=a:
    print("2 tasi teng")

# 39
if str(n) == str(n)[::-1]:
    print("Palindrom")

# 40
d,m,y = map(int,input().split())
if 1<=m<=12 and 1<=d<=31:
    print("To‘g‘ri sana")


    # 41
print(max(map(int,str(n))))

# 42
if 1 <= n <= 3999:
    print("Mos")

# 43 (ot yurishi)
x1,y1,x2,y2 = map(int,input().split())
if (abs(x1-x2), abs(y1-y2)) in [(1,2),(2,1)]:
    print("Ha")

# 44
d1,m1,y1 = map(int,input().split())
d2,m2,y2 = map(int,input().split())
if (y1,m1,d1) > (y2,m2,d2):
    print("1 katta")

# 45
p = input()
if len(p)>=8 and any(c.isdigit() for c in p):
    print("Medium")

# 46
age = int(input())
salary = int(input())
debt = int(input())
if age>21 and salary>1000 and debt<500:
    print("Kredit bor")

# 47 (oddiy tekshiruv)
if a < x < b:
    print("Ichida")

# 48
if b*b - 4*a*c >= 0:
    print("Ildiz bor")

# 49
dist = int(input())
if dist < 5:
    print(5000)
else:
    print(10000)

# 50
a,b = map(int,input().split())
if a > b:
    print("Win")
elif a < b:
    print("Lose")
else:
    print("Draw")