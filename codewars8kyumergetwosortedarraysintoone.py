#https://www.codewars.com/kata/5899642f6e1b25935d000161/train/python
'''
Merge two sorted arrays into one 8 kyu

You are given two sorted arrays that contain only integers. These arrays may be sorted in either ascending or descending order. Your task is to merge them into a single array, ensuring that:

The resulting array is sorted in ascending order.

Any duplicate values are removed, so each integer appears only once.

If both input arrays are empty, return an empty array.

No input validation is needed, as both arrays are guaranteed to contain zero or more integers.

Examples (input -> output)
* [1, 2, 3, 4, 5], [6, 7, 8, 9, 10] -> [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

* [1, 3, 5, 7, 9], [10, 8, 6, 4, 2] -> [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

* [1, 3, 5, 7, 9, 11, 12], [1, 2, 3, 4, 5, 10, 12] -> [1, 2, 3, 4, 5, 7, 9, 10, 11, 12]
Happy coding!
'''
def merge_arrays(arr1, arr2):
    return list(sorted(set(arr1 + arr2)))


print(merge_arrays([1, 2, 3, 4], [5, 6, 7, 8])) #print [1, 2, 3, 4, 5, 6, 7, 8]
print(merge_arrays([1, 3, 5, 7, 9], [10, 8, 6, 4, 2])) #print [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(merge_arrays([1, 3, 5, 7, 9, 11, 12], [1, 2, 3, 4, 5, 10, 12])) #print [1, 2, 3, 4, 5, 7, 9, 10, 11, 12]

numberlist1 = [1, 3, 5, 7, 9, 11, 12]
numberlist2 = [1, 2, 3, 4, 5, 10, 12]
print(numberlist1 + numberlist2) #print [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(sorted(numberlist1 + numberlist2)) #print [1, 1, 2, 3, 3, 4, 5, 5, 7, 9, 10, 11, 12, 12]
print(list(set(sorted(numberlist1 + numberlist2)))) #print [1, 2, 3, 4, 5, 7, 9, 10, 11, 12]
