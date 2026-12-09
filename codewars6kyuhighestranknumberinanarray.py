#https://www.codewars.com/kata/5420fc9bb5b2c7fd57000004/train/python
'''
Highest Rank Number in an Array 6 kyu

Complete the method which returns the number which is most frequent in the given input array. If there is a tie for most frequent number, return the largest number among them.

Note: no empty arrays will be given.

Examples
[12, 10, 8, 12, 7, 6, 4, 10, 12]              -->  12
[12, 10, 8, 12, 7, 6, 4, 10, 12, 10]          -->  12
[12, 10, 8, 8, 3, 3, 3, 3, 2, 4, 10, 12, 10]  -->   3
'''
def highest_rank(arr):
    uniquenumbers = list(set(arr))
    answerdictionary = {}
    for eachuniquenumbers in uniquenumbers:
        eachuniquenumberscount = arr.count(eachuniquenumbers)
        answerdictionary[eachuniquenumbers] = eachuniquenumberscount
    return sorted(zip(answerdictionary.values(), answerdictionary.keys()))[-1][-1]


print(highest_rank([12, 10, 8, 12, 7, 6, 4, 10, 12])) #print 12
print(highest_rank([12, 10, 8, 12, 7, 6, 4, 10, 10])) #print 10
print(highest_rank([12, 10, 8, 12, 7, 6, 4, 10, 12, 10])) #print 12
print(highest_rank([12, 10, 8, 8, 3, 3, 3, 3, 2, 4, 10, 12, 10])) #print 3
print(highest_rank([1, 2, 3])) #print 3
print(highest_rank([1, 1, 2, 3])) #print 1
print(highest_rank([1, 1, 2, 2, 3])) #print 2


numberslist = [12, 10, 8, 12, 7, 6, 4, 10, 12]
numberslist = [12, 10, 8, 12, 7, 6, 4, 10, 12, 10, 10, 12]
uniquenumbers = list(set(numberslist))
print(uniquenumbers) #print [4, 6, 7, 8, 10, 12]
answerdictionary = {}
for eachuniquenumbers in uniquenumbers:
    eachuniquenumberscount = numberslist.count(eachuniquenumbers)
    print(eachuniquenumbers, eachuniquenumberscount) #print 4 1
    answerdictionary[eachuniquenumbers] = eachuniquenumberscount
print("\n")

print(answerdictionary) #print {4: 1, 6: 1, 7: 1, 8: 1, 10: 4, 12: 4}
print(sorted(zip(answerdictionary.values(), answerdictionary.keys()))) #print [(1, 4), (1, 6), (1, 7), (1, 8), (4, 10), (4, 12)]
print(sorted(zip(answerdictionary.values(), answerdictionary.keys()))[-1]) #print (4,12)
print(sorted(zip(answerdictionary.values(), answerdictionary.keys()))[-1][-1]) #print 12
print(type(sorted(zip(answerdictionary.values(), answerdictionary.keys()))[-1][-1])) #print <class 'int'>

#User solution
from collections import Counter

def highest_rank(arr):
    if arr:
        c = Counter(arr)
        m = max(c.values())
        return max(k for k, v in c.items() if v == m)

def highest_rank(arr):
    return max(sorted(arr, reverse=True), key=arr.count)
