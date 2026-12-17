#https://www.codewars.com/kata/5592e3bd57b64d00f3000047/train/python
'''
Build a pile of Cubes 6 kyu

Your task is to construct a building which will be a pile of n cubes. RM:  error should be m cubes?  The cube at the bottom will have a volume of n^3, the cube above will have volume of (n−1)^3 and so on until the top which will have a volume of 1^3.

You are given the total volume m of the building. Being given m can you find the number n of cubes you will have to build?

The parameter of the function findNb (find_nb, find-nb, findNb, ...) will be an integer m and you have to return the integer n such as n^3+(n-1)^3+(n-2)^3+. . .+1^3=m if such a n exists or -1 if there is no such n.

Examples:
findNb(1071225) --> 45

findNb(91716553919377) --> -1

Google AI help explanation

Find the integer n for which n^3+(n-1)^3+(n-2)^3+(n-3)^3+...+1^3 = m.  Return n if an exact match exists.  Return -1 if no match exists.


The math shortcut.  The sum of the first n cubes is equal to the square of the n-th triangular number:  1^3+2^3+...+n^3=(n(n+1)/2)^2.  You accumulate the total or subtract cube volumes from m in a loop.  Stop when you calculate m exactly, go over the total, or compute t=sqrt(m) anc check if t is an integer which matches (n(n+1)/2).

RM:  Start n at 1.  Start total at 0.  Cube n.  Add n^3 to the total.  Repeat by adding 1 to n.  Cube the added 1 to n.  Add the previous total and the added 1 to n for the new total.  Repeat.  Stop when total equals the target m.  If m is greater than total, then stop with the answer -1.
'''
def find_nb(m):
    n = 0
    total = 0
    while total < m:
        n += 1
        total += (n**3)
    return n if total == m else -1


print(find_nb(1071225)) #print 45
print(find_nb(4)) #print -1
print(find_nb(16)) #print -1
print(find_nb(4183059834009)) #print 2022
print(find_nb(24723578342962)) #print -1
print(find_nb(135440716410000)) #print 4824
print(find_nb(40539911473216)) #print 3568
print(find_nb(26825883955641)) #print 3218

mvariable = 1071225
ncounter = 0
total = 0
while total < mvariable:
    ncounter += 1
    #total += ncounter**3
    print(f"ncounter is {ncounter}.  mvariable {mvariable} doesn't equal total {total+(ncounter**3)}={total}+{(ncounter**3)} or ({ncounter}^3)")
    total = total + (ncounter**3)
    if total == mvariable:
        print("Success total equals mvariable", total, mvariable)
        break

'''
ncounter is 1.  mvariable 1071225 doesn't equal total 1=0+1 or (1^3)
ncounter is 2.  mvariable 1071225 doesn't equal total 9=1+8 or (2^3)
ncounter is 3.  mvariable 1071225 doesn't equal total 36=9+27 or (3^3)
ncounter is 4.  mvariable 1071225 doesn't equal total 100=36+64 or (4^3)
ncounter is 5.  mvariable 1071225 doesn't equal total 225=100+125 or (5^3)
...
ncounter is 42.  mvariable 1071225 doesn't equal total 815409=741321+74088 or (42^3)
ncounter is 43.  mvariable 1071225 doesn't equal total 894916=815409+79507 or (43^3)
ncounter is 44.  mvariable 1071225 doesn't equal total 980100=894916+85184 or (44^3)
ncounter is 45.  mvariable 1071225 doesn't equal total 1071225=980100+91125 or (45^3)
Success total equals mvariable 1071225 1071225
'''

#Google AI
def find_nb(m):
    n = 0
    total = 0
    while total < m:
        n += 1
        total += n ** 3
    return n if total == m else -1

#User solution
def find_nb(m):
    n = 1
    volume = 0
    while volume < m:
        volume += n**3
        if volume == m:
            return n
        n += 1
    return -1

def find_nb(m):
    '''
    n cube sum m = (n*(n+1)//2)**2
    then n**2 < 2*m**0.5 < (n+1)**2
    and we can proof that for any n, 0.5 > (2*m**0.5)**0.5 - n**2 > 2**0.5 - 1 > 0.4
    '''
    n = int((2 * m**0.5)**0.5)
    if (n * (n + 1) // 2)**2 != m:
        return -1
    return n
