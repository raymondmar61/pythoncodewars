#https://www.codewars.com/kata/52aeb2f3ad0e952f560005d3/train/python
'''
Sort the Gift Code 7 kyu

Happy Holidays fellow Code Warriors!
Santa's senior gift organizer Elf developed a way to represent up to 26 gifts by assigning a unique alphabetical character to each gift. After each gift was assigned a character, the gift organizer Elf then joined the characters to form the gift ordering code.

Santa asked his organizer to order the characters in alphabetical order, but the Elf fell asleep from consuming too much hot chocolate and candy canes! Can you help him out?

Sort the Gift Code
Write a function called sortGiftCode/sort_gift_code/SortGiftCode that accepts a string containing up to 26 unique alphabetical characters, and returns a string containing the same characters in alphabetical order.

Examples (Input -- => Output):
"abcdef"                      -- => "abcdef"
"pqksuvy"                     -- => "kpqsuvy"
"zyxwvutsrqponmlkjihgfedcba"  -- => "abcdefghijklmnopqrstuvwxyz"
'''
def sort_gift_code(code):
    code = code.replace(" ", "") #remove any spaces
    codelist = [*code] #convert string to list of letters or string to individual letters
    codelist.sort() #sort convereted string
    return "".join(codelist) #print kpqsuvy


print(sort_gift_code("abcdef")) #print abcdef
print(sort_gift_code("pqksuvy")) #print kpqsuvy
print(sort_gift_code("zyxwvutsrqponmlkjihgfedcba")) #print abcdefghijklmnopqrstuvwxyz

multipleletters = "pqksuvy"
multipleletters = multipleletters.replace(" ", "")
print([*multipleletters]) #print ['p', 'q', 'k', 's', 'u', 'v', 'y']
multipleletterslist = [*multipleletters]
print(multipleletterslist) #print ['p', 'q', 'k', 's', 'u', 'v', 'y']
multipleletterslist.sort()
print(multipleletterslist) #print ['k', 'p', 'q', 's', 'u', 'v', 'y']
print("".join(multipleletterslist)) #print kpqsuvy
