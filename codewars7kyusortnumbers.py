#https://www.codewars.com/kata/5174a4c0f2769dd8b1000003/train/python
'''
Sort Numbers 7 kyu

Finish the solution so that it sorts the passed in array of numbers. If the function passes in an empty array or null/nil value then it should return an empty array.

For example:

solution([1,2,3,10,5]) # should return [1,2,3,5,10]
solution(None) # should return []
'''
def solution(nums):
    if nums:
        return sorted(nums)
    else:
        return []
print(solution([1,2,3,10,5])) #print [1,2,3,5,10]
print(solution(None)) #print []
print(solution([])) #print []
print(solution([20,2,10])) #print [2,10,20]
print(solution([2,20,10])) #print [2,10,20]

arraynumbers = [1, 2, 3, 10, 5]
print(arraynumbers) #print [1, 2, 3, 10, 5]
arraynumbers.sort()
print(arraynumbers) #print [1, 2, 3, 5, 10]
arraynumbers = [1, 2, 3, 10, 5]
print(sorted(arraynumbers)) #print [1, 2, 3, 5, 10]
arraynumbers = None
if arraynumbers:
    print("love")
else:
    print([]) #print []
    print(type([])) #print <class 'list'>
