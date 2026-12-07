def toContinue():
	input("Return to continue...")
	print()
def lineout():
	print("-" * 50)
def toLoop():
	input("--This program will restart on the next return--")
def isFloat(value):
	if value.replace(".","",1).replace("-","",1).isdigit():
		return True
	return False
def inputInteger(error):
	number = input()
	while not number.isdigit():
		number = input(error)
	return int(number)
def inputString(options, error):
	entry = input()
	while not entry.strip().lower() in options:
		entry = input(error)
	return entry
def inputFile(error):
	while True:
		try:
			file = open(input(), "r", encoding = "utf-8").readlines()
			return file
		except FileNotFoundError:
			print(error,end=" ")
def filetoList(fileInQuestion):
	lst = []
	for line in fileInQuestion:
		lst.append(line.strip("\n"))
	return lst
def filetoTable(fileInQuestion, separation):
	lst = []
	for line in fileInQuestion:
		lst.append(line.strip("\n").split(separation))
	return lst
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
		newdeck.append(deck.pop(random.randint(len(deck))))
	return newdeck
def columnSorting(column, table, reversing):
	for index in range(1,len(table)):
		temp = table.pop([index])
		if not reversing:
			while index > 0 and temp[column-1] < table[index-1][column-1]:
				index -= 1
		else:
			while index > 0 and temp[column-1] > table[index-1][column-1]:
				index -= 1
		table.insert(temp, index)