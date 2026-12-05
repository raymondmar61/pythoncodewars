#https://www.codewars.com/kata/57a049e253ba33ac5e000212/train/python
'''
Factorial 7 kyu
'''

'''
RM:  Ran function factorialrecursive returned RecursionError: maximum recursion depth exceeded in comparison
def factorialrecursive(x):
    if x == 1: #Base condition
        return 1
    else:
        print(f"Else statement x value is {x}.")
        return x * factorialrecursive(x - 1)
'''
def factorial(n):
    result = 1
    if n > 0:
        for y in range(1, n + 1):
            result = result * y
        return result


print(factorial(0)) #print 1
print(factorial(1)) #print 1
print(factorial(2)) #print 2
print(factorial(3)) #print 6
print(factorial(4)) #print 24
print(factorial(5)) #print 120
print(factorial(6)) #print 720
print(factorial(7)) #print 5040

#Use math module
import math
def factorial(n):
    return math.factorial(n)


print(factorial(0)) #print 1
print(factorial(1)) #print 1
print(factorial(2)) #print 2
print(factorial(3)) #print 6
print(factorial(4)) #print 24
print(factorial(5)) #print 120
print(factorial(6)) #print 720
print(factorial(7)) #print 5040
