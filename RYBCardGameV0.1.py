validIdentities = [
#format: [username, password, special flags (empty if none)]
["John Smith", "genericPassword3", ""]
["ILikePinCodes", "1234", ""]
["Guest", "pass", ""]
["adminAccount", "admin", "ADMIN"] #maybe give anyone who logs into here debugging tools? use a variable passed into functions and stuff as a flag for this (set as true when admin credentials are entered)
["slavingMyLifeAwayAtThis","aargh", ""]
["TitleCaseIsBestYall","LookAtThis", ""]
["obviouslyItsCamelCase", "itsTheRecognisedStandard", ""]
["why_not_underscores", "look_at_how_it_distinguishes_the_words_better", ""]
["wHyNotUNderScoRES", "urDumb3", ""]
["GUYS", "just use spaces like a normal person", ""]
["Hotel", "Trivago"]
["NothingBeatsAJet2Holiday", "except a wooden mallet"]
["potato salad", "its an inside joke you wouldnt get it"]
["theBricker", "why so unbricked? *bricks your game*", "BRICK"] #stops you from playing and prints a troll message
]    

deck = [
#format: [number, colour]
#colours are red, black and yellow
#numbers are 1 to 10
[1, "R"]
[2, "R"]
[3, "R"]
[4, "R"]
[5, "R"]
[6, "R"]
[7, "R"]
[8, "R"]
[9, "R"]
[10, "R"]
[1, "Y"]
[2, "Y"]
[3, "Y"]
[4, "Y"]
[5, "Y"]
[6, "Y"]
[7, "Y"]
[8, "Y"]
[9, "Y"]
[10, "Y"]
[1, "B"]
[2, "B"]
[3, "B"]
[4, "B"]
[5, "B"]
[6, "B"]
[7, "B"]
[8, "B"]
[9, "B"]
[10, "B"]
]

hand1 = [] 
hand2 = []
#use pop() and insert() and randint for shuffling - take out a random card and put it at a random place using insert()

def shuffle(funcDeck):
    