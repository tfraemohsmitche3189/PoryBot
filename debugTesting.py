import random

def diceRoll(firstDie, secondDie = 0, explosion = True):
    explosionList = []
    for i in range(2): # This can NOT be the best way to handle this but uhhhhh
        if i == 0:            
            explosionCount = 1
            while True:
                firstResult = random.randint(1, firstDie)
                if firstResult == firstDie * explosionCount:
                    explosionCount += 1
                    explosionList.append(firstResult)
                    firstResult += firstResult
                else:
                    break
        if secondDie == 0:
           continue
        elif i == 1:
            explosionCount = 1 # There's probably a more graceful way to do this than just resetting the count but eh
            while True:
                secondResult = random.randint(1, secondDie)
                if secondResult == secondDie * explosionCount:
                    explosionCount += 1
                    explosionList.append(secondResult) # I think this means on the unlikely chance that both dice explode they'll be in the same list. 
                                                       # I should figure out how to avoid that. Later.
                    secondResult += secondResult
                else:
                    break
    return(firstResult, secondResult, explosionList)

while True:
    firstDie = int(input("Enter the first die size: "))
    if firstDie <= 12 and firstDie % 2 == 0 or firstDie >= 4 and firstDie % 2 == 0:
        secondDie = int(input("Enter the second die size: "))
        if secondDie <= 12 and secondDie % 2 == 0 or secondDie >= 4 and secondDie % 2 == 0:
            print(diceRoll(firstDie, secondDie))
        else:
            print("Bad die size! Second die ")
    else:
        print("Bad die size! First die ")