import functions
coordinates = []
paragraphs = []
storylines = {}
for key in functions.filetoList(open("keys.txt", "r").readlines()):
    coordinates.append(key)
for value in functions.filetoList(open("values.txt", "r").readlines()):
    paragraphs.append(value)
for index in range(len(coordinates)):
    storylines[coordinates[index]] = paragraphs[index]
print(storylines)