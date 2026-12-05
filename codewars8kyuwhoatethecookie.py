#https://www.codewars.com/kata/55a996e0e8520afab9000055/train/python
'''
Who ate the cookie? 8 kyu

For this problem you must create a program that says who ate the last cookie.

If the input is a string then "Zach" ate the cookie.

If the input is a float or an int then "Monica" ate the cookie.

If the input is anything else "the dog" ate the cookie.

The way to return the statement is: "Who ate the last cookie? It was (name)!"

Ex: Input = "hi" --> Output = "Who ate the last cookie? It was Zach! (The reason you return Zach is because the input is a string)

Note: Make sure you return the correct message with correct spaces and punctuation.

Please leave feedback for this kata. Cheers!
'''
def cookie(x):
    xtype = type(x)
    if xtype == str:
        return "Who ate the last cookie? It was Zach!"
    elif xtype == int or xtype == float:
        return "Who ate the last cookie? It was Monica!"
    else:
        return "Who ate the last cookie? It was the dog!"


print(cookie("Ryan")) #print "Who ate the last cookie? It was Zach!"
print(cookie(2.3)) #print "Who ate the last cookie? It was Monica!"
print(cookie(26)) #print "Who ate the last cookie? It was Monica!"
print(cookie(True)) #print "Who ate the last cookie? It was the dog!"

whoatelastcookie = 5.5
whoatelastcookietype = type(whoatelastcookie)
print(whoatelastcookietype) #print <class 'float'>
if whoatelastcookietype == str:
    print("love")
elif whoatelastcookietype == int or whoatelastcookietype == float:
    print("love 2") #print love 2
else:
    print("the dog")

#User solution
def cookie(x):
    return "Who ate the last cookie? It was %s!" % {str: "Zach", float: "Monica", int: "Monica"}.get(type(x), "the dog")
