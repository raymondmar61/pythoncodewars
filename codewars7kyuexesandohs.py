#https://www.codewars.com/kata/55908aad6620c066bc00002a/train/python
'''
Exes and Ohs 7 kyu

Check to see if a string has the same amount of 'x's and 'o's. The method must return a boolean and be case insensitive. The string can contain any char.

Examples input/output:

XO("ooxx") => true
XO("xooxx") => false
XO("ooxXm") => true
XO("zpzpzpp") => true // when no 'x' and 'o' is present should return true
XO("zzoo") => false
'''
def xo(s):
    s = s.lower()
    if s.count("o") == s.count("x"):
        return True
    else:
        return False


print(xo("ooxx")) #print True
print(xo("xooxx")) #print False
print(xo("ooxXm")) #print True
print(xo("zpzpzpp")) #print True
print(xo("zzoo")) #print False
print(xo("oxOx")) #print True
print(xo("")) #print True


xostring = "XOXO"
xostringlower = xostring.lower()
print(xostringlower.count("o")) #print 2
print(xostringlower.count("x")) #print 2
counto = xostringlower.count("o")
countx = xostringlower.count("x")
print(counto == countx) #print True
