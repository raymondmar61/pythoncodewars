#https://www.codewars.com/kata/582e0e592029ea10530009ce/train/python
'''
Duck Duck Goose 8 kyu

The objective of Duck, duck, goose is to walk in a circle, tapping on each player's head until one is chosen.

Task:

Given an array of Player objects and a position (first position is 1), return the name of the chosen Player.
name is a property of Player objects, e.g Player.name.  RM:  An array or a list of the players as a string and a position as an integer.

Example:

duck_duck_goose([a, b, c, d], 1) should return a.name
duck_duck_goose([a, b, c, d], 5) should return a.name
duck_duck_goose([a, b, c, d], 4) should return d.name

Random input limits:

6 <= Players <= 50
5000 <= Position <= 50000
'''
def duck_duck_goose(players, goose):
    numberofplayers = len(players)
    counter = 1
    while True:
        if counter > numberofplayers:
            counter = 1
            goose = goose - numberofplayers
        if counter == goose:
            return players[goose - 1]
            break
        else:
            counter += 1


print(duck_duck_goose(["a", "b", "c", "d"], 1)) #print a
print(duck_duck_goose(["a", "b", "c", "d"], 5)) #print a
print(duck_duck_goose(["a", "b", "c", "d"], 4)) #print d
players = [name for name in "abcdcefghz"]
print(players) #print ['a', 'b', 'c', 'd', 'c', 'e', 'f', 'g', 'h', 'z']
print(duck_duck_goose(players, 1)) #print a
print(duck_duck_goose(players, 3)) #print c
print(duck_duck_goose(players, 10)) #print z
print(duck_duck_goose(players, 20)) #print z
print(duck_duck_goose(players, 30)) #print z
print(duck_duck_goose(players, 18)) #print g
print(duck_duck_goose(players, 28)) #print g
print(duck_duck_goose(players, 12)) #print b
print(duck_duck_goose(players, 2)) #print b
print(duck_duck_goose(players, 7)) #print f

playerslist = ["a", "b", "c", "d"]
numberofplayers = len(playerslist)
chosenplayergoose = 1
print(playerslist) #print ["a", "b", "c", "d"]
print(numberofplayers) #print 4
print(playerslist[chosenplayergoose - 1]) #print b
print(playerslist * 2) #print ['a', 'b', 'c', 'd', 'a', 'b', 'c', 'd']

chosenplayergoose = 5
counter = 1
while True:
    print("numberofplayers", numberofplayers)
    print("counter chosenplayergoose", counter, chosenplayergoose)
    if counter > numberofplayers:
        counter = 1
        chosenplayergoose = chosenplayergoose - numberofplayers
    if counter == chosenplayergoose:
        print("chase is on chosenplayergoose", chosenplayergoose)
        print(playerslist[chosenplayergoose - 1])
        break
    else:
        counter += 1
'''
numberofplayers 4
counter chosenplayergoose 1 5
numberofplayers 4
counter chosenplayergoose 2 5
numberofplayers 4
counter chosenplayergoose 3 5
numberofplayers 4
counter chosenplayergoose 4 5
numberofplayers 4
counter chosenplayergoose 5 5
chase is on chosenplayergoose 1
a
'''

#User solution
def duck_duck_goose(players, goose):
    return players[(goose % len(players)) - 1].name
'''
#Google AI
Because the circle wraps around when you reach the end of the array, modulo math (%) makes finding the right player straightforward:
• Convert the 1-based count to a 0-based index: (goose - 1)
• Wrap around the array length n: index = (goose - 1) % players.length
• Return players[index].name

Example Walkthrough

Suppose players has 4 people (["a", "b", "c", "d"]) and goose = 6:
1. Count 1 → "a" (index 0)
2. Count 2 → "b" (index 1)
3. Count 3 → "c" (index 2)
4. Count 4 → "d" (index 3)
5. Count 5 → "a" (wraps back to index 0)
6. Count 6 → "b" (index 1)
Using the formula: (6 - 1) % 4 = 5 % 4 = 1, which lands on "b".
'''