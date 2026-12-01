inputFile = open("input.txt", "r")

uniqueArr = []
countDict = {}
topValuesArr = []
bottomValuesArr = []

for line in inputFile:
    if int(line) not in uniqueArr:
        uniqueArr.append(int(line))
        countDict.update({line : 1})
    else:
        countDict.update({line : countDict[line] + 1})

i = 0
while i < 3:
    countDictMax = max(countDict, key=countDict.get)
    topValuesArr.append(int(countDictMax))
    countDict.pop(countDictMax)
    i +=1

result = topValuesArr[0] * topValuesArr[1] * topValuesArr [2]

print(result)

i = 0
while i < 3:
    countDictMin = min(countDict, key=countDict.get)
    bottomValuesArr.append(int(countDictMin))
    countDict.pop(countDictMin)
    i +=1

result = bottomValuesArr[0] * bottomValuesArr[1] * bottomValuesArr [2]

print(result)