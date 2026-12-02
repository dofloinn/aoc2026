inputFile = open("input.txt", mode="r")

inputList = []

for char in inputFile:
    inputList += list(char)

colourDict = {"r" : 1, "o" : 2, "y" : 3, "g" : 4, "b" : 5, "v": 6}

dictLen = len(colourDict)

# part 1

# start startLetter at 1 because the instructions say start at red
startLetter = 1
nextLetter = 0
counter = 0


for letter in inputList:
    if letter != '\n':
        nextLetter = int(colourDict[letter])

        if nextLetter - startLetter == 0:
            counter += dictLen
        elif nextLetter - startLetter > 0:
            counter += nextLetter - startLetter
        elif nextLetter - startLetter < 0:
            counter += (nextLetter + dictLen) - startLetter

        startLetter = nextLetter

print(counter)

# part 2
uniqueArr = []
countDict = {}

# robbed this from yesterday
for letter in inputList:
    if letter not in uniqueArr and letter != '\n':
        uniqueArr.append(letter)
        countDict.update({letter : 1})
    elif letter != '\n':
        countDict.update({letter : countDict[letter] + 1})

# multiply each instruction by the amount of times it appears (in this case 6)
# then, subtract one time to account for changing to the next least efficient number
for letter in countDict:
    countDict.update({letter: (countDict[letter] * dictLen) - dictLen})

# start the counter with the amount of times the instruction changed 
# multiplied by the amount of distance travelled during instruction change
counter2 = (dictLen - 1) * (dictLen - 1)

for letter in countDict:
    counter2 += countDict[letter]

print(counter2)