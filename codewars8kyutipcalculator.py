#https://www.codewars.com/kata/56598d8076ee7a0759000087/train/python
'''
Tip Calculator 8 kyu

Complete the function, which calculates how much you need to tip based on the total amount of the bill and the service.

You need to consider the following ratings:

Terrible: tip 0%
Poor: tip 5%
Good: tip 10%
Great: tip 15%
Excellent: tip 20%
The rating is case insensitive (so "great" = "GREAT"). If an unrecognised rating is received, then you need to return:

"Rating not recognised" in Javascript, Python and Ruby...
...or null in Java
...or -1 in C#
Because you're a nice person, you always round up the tip, regardless of the service.
'''
import math
def calculate_tip(amount, rating):
    rating = rating.lower()
    if rating == "terrible":
        return 0
    elif rating == "poor":
        return math.ceil(amount * 0.05)
    elif rating == "good":
        return math.ceil(amount * 0.10)
    elif rating == "great":
        return math.ceil(amount * 0.15)
    elif rating == "excellent":
        return math.ceil(amount * 0.20)
    else:
        return "Rating not recognised"


print(calculate_tip(30, "poor")) #print 2
print(calculate_tip(20, "Excellent")) #print 4
print(calculate_tip(20, "hi")) #print Rating not recognised
print(calculate_tip(107.65, "GReat")) #print 17
print(calculate_tip(20, "great!")) #print Rating not recognised

rating = "GReat"
totalamount = 107.65
rating = rating.lower()
if rating == "terrible":
    print(0)
elif rating == "poor":
    print(math.ceil(totalamount * 0.05))
elif rating == "good":
    print(math.ceil(totalamount * 0.10))
elif rating == "great":
    print(math.ceil(totalamount * 0.15)) #print 17
elif rating == "excellent":
    print(math.ceil(totalamount * 0.20))
else:
    print("Rating not recognized")
