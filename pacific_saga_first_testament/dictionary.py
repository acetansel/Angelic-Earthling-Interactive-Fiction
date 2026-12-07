import functions
coordinates = []
paragraphs = []
storylines = {}
for key in functions.filetoList(functions.inputFile("Again: ").readlines()):
    coordinates.append(key)
for value in functions.filetoList(functions.inputFile("Again: ").readlines()):
    paragraphs.append(value)
for index in range(len(coordinates)):
    storylines[coordinates[index]] = paragraphs[index]
print(storylines)