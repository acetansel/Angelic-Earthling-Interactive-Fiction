import os
def toContinue():
	input("Return to continue...")
def lineout():
	print("-" * 50)
def toLoop():
	input("This program will now restart on the next key")
def isFloat(value):
	if value.replace(".","",1).replace("-","",1).isdigit():
		return True
	return False
def inputInteger(error):
	number = input()
	while not isFloat(number):
		number = input(error)
	return int(number)
def inputString(options, error):
	entry = input().strip()
	while not entry in options:
		entry = input(error).strip().lower()
	return entry
def inputFile(error):
	while True:
		try:
			filename = open(input(), "r", encoding = "utf-8")
			return filename
		except FileNotFoundError:
			filename = open(input(error))
def filetoOneVarList(fileInQuestion):
	list = []
	for line in fileInQuestion:
		list.append(line.strip("\n"))
	return list
def filetoTwoVarList(fileInQuestion, splittingItem):
	list = []
	for line in fileInQuestion:
		list.append(line.split(splittingItem).strip("\n"))
	return list
def yes_no(question):
	answer = input(question).strip().upper()
	yes = True
	no = False
	if len(answer) == 0:
		return yes
	elif answer[0] == "Y":
		return yes
	elif answer[0] == "N":
		return no
	else:
		return no
def randomize(deck):
	import random
	newdeck = []
	for iteration in deck[:]:
		newdeck.append(deck.pop(random.randint(0,len(deck))))
	return newdeck
def columnSorting(columnNum, table, reversing):
	tracking = {}
	columnTracking = []
	sortedtable = []
	for row in table:
		columnTracking.append(row[columnNum])
		tracking[row[columnNum]] = row
	columnTracking.sort()
	if reversing == True:
		columnTracking.reverse()
	for key in columnTracking:
		sortedtable.extend(tracking[key])
	return sortedtable
def filetoOneVarList(fileInQuestion):
	list = []
	for line in fileInQuestion:
		list.append(line.strip("\n"))
	return list
def lineCreator():
	filename = input("Name the file: ")
	print("How many lines: ", end="")
	length = inputInteger("Line number: ")
	lines = open("filename.txt", "w")
	for i in range(length):
		lines.write("\n")		
while True:
	if input("Listing or Lining? ").strip().lower() == "listing":
		open("lines.txt", "w", encoding = "utf-8").write(str(filetoOneVarList(open("story.txt", "r", encoding = "utf-8"))))
	else:
		lineCreator()
