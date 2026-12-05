#https://www.codewars.com/kata/56a25ba95df27b7743000016/train/python
'''
Validate a numeric code 8 kyu

Basic regex tasks. Write a function that takes in a numeric code of any length (passed as an integer). The function should check if the code begins with 1, 2, or 3 and return true if so. Return false otherwise.

You can assume the input will always be a number.

RM:  Convert the integer to a string
'''
import re
def validate_code(code):
    if re.match(r"[123]", str(code)):
        return True
    else:
        return False


print(validate_code(123)) #print True
print(validate_code(248)) #print True
print(validate_code(8)) #print False
print(validate_code(321)) #print True
print(validate_code(9453)) #print False

numericcode = 345
#The match() method searches the beginning of a string for a match.  match() method works the same as search() method.  match() method checks at the beginning of the string.  search() method checks anywhere in the string.
#The search() method searches the string for a match.  The search method looks for the first occurrence which matches the regular expression.  If there is a match, then it returns a Match object of type SRE_Match containing the matching substring.  re.search(pattern, string, flags=0).  The pattern is the regular expression used in the matching process, string is the string to be searched, flags are optional flags to modify the search operation; for example, flags=re.IGNORECASE for case insensitive.  The match object's group method returns the substring or actual matched text.  The search() method returns None if the regex pattern is not found in the string.
print(re.match("345", str(numericcode))) #print <re.Match object; span=(0, 3), match='345'>
print(re.match("345", str(numericcode)) is True) #print False
print(re.match("345", str(numericcode)) == True) #print False
if re.match("345", str(numericcode)):
    print("True") #print True
print(re.match(r"[123]*", str(numericcode))) #print <re.Match object; span=(0, 1), match='3'>
print("\n")
if re.match(r"[123]", str(numericcode)):
    print("True found 1, 2, or 3 as the first digit") #print True found 1, 2, or 3 as the first digit
else:
    print("False found 1, 2, or 3 as the first digit")

#Google AI
import re

def validate_code(code):
    return bool(re.match(r"^[123]", str(code)))

#User solutions no regular expressions
def validate_code(code):
    return str(code).startswith(('1', '2', '3'))
def validate_code(code):
    return str(code)[0] in '123'

#User solutions
def validate_code(code):
    import re
    return bool(re.match(r"^[123]\d*$", str(code)))
def validate_code(code):
    import re
    return bool(re.match('[123]', str(code)))
