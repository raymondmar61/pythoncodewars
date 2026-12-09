#https://www.codewars.com/kata/566fc12495810954b1000030/train/python
'''
Count the Digit 7 kyu

Take an integer n (n >= 0) and a digit d (0 <= d <= 9) as an integer.

Square all numbers k (0 <= k <= n) between 0 and n.

Count the numbers of digits d used in the writing of all the k**2.

Implement the function taking n and d as parameters and returning this count.

Examples:
n = 10, d = 1 
the k*k are 0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100
We are using the digit 1 in: 1, 16, 81, 100. The total count is then 4.

The function, when given n = 25 and d = 1 as argument, should return 11 since
the k*k that contain the digit 1 are:
1, 16, 81, 100, 121, 144, 169, 196, 361, 441.
So there are 11 digits 1 for the squares of numbers between 0 and 25.

Note that 121 has twice the digit 1.
'''
def nb_dig(n, d):
    numberslistsquared = [n**2 for n in range(0, n + 1)]
    numberslistsquaredstring = list(map(str, numberslistsquared))
    combinenumbers = "".join(numberslistsquaredstring)
    return combinenumbers.count(str(d))


print(nb_dig(10, 1)) #print 4
print(nb_dig(25, 1)) #print 11
print(nb_dig(5750, 0)) #print 4700
print(nb_dig(11011, 2)) #print 9481
print(nb_dig(12224, 8)) #print 7733
print(nb_dig(11549, 1)) #print 11905
print(nb_dig(14550, 7)) #print 8014
print(nb_dig(8304, 7)) #print 3927
print(nb_dig(10576, 9)) #print 7860
print(nb_dig(12526, 1)) #print 13558
print(nb_dig(7856, 4)) #print 7132
print(nb_dig(14956, 1)) #print 17267

numberslist = [n for n in range(0, 26)]
print(numberslist) #print [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
numberslistsquared = [n**2 for n in range(0, 26)]
print(numberslistsquared) #print [0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400, 441, 484, 529, 576, 625] RM:  there are 11 one digits.  d=1
numberslistsquaredstring = list(map(str, numberslistsquared))
combinenumbers = "".join(numberslistsquaredstring)
print(combinenumbers) #print 0149162536496481100121144169196225256289324361400441484529576625
print(combinenumbers.count("1")) #print 11

#User solution
def nb_dig(n, d):
    return sum(str(i * i).count(str(d)) for i in range(n + 1))
