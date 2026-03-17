#Write a program to find the sum of natural numbers.

input1 = int(input("What number do you want to add up to?"))

i = 1

b = 0
while(i<=input1):
    b = i + b
    i = i + 1

print(b)
