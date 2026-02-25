# Fibonacci Series in Python

n = int(input("Enter how many numbers you want: "))

a = 0
b = 1

print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    n = int(input("Enter how many numbers you want: "))

a = 0
b = 1
count = 0

print("Fibonacci Series:")

while count < n:
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    count += 1