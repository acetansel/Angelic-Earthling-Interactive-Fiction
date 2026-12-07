import functions
def rightPrinting(block):
	print()
	if "*n*" in block:
		scroll = block.split("*n*")
		for line in scroll[:-2]:
			input(line)
		print()
		print(scroll[-1], end="  ")
	else:
		print(block, end=" ")
def yes_no():
	answer = input().upper().strip()
	if len(answer) == 0:
		return 0
	elif answer[0] == "Y":
		return 1
	elif answer[0] == "N":
		return 2
	else:
		return 3
def novel_of(arc):
	import random			
	coordinates = ""
	while coordinates in arc.keys():
		rightPrinting(arc[coordinates])
		result = yes_no()
		if result == 1:
			coordinates += "1"
		elif result == 2:
			coordinates += "0"
		elif result == 3:
			coordinates += str(random.randint(0,1))
		else:
			if len(coordinates) > 0:
				coordinates.pop()
		if coordinates == "01":
			coordinates = "000011"
		if coordinates == "001":
			coordinates == "000010"
		if coordinates == "0001":
			coordinates == "00001"
		if coordinates == "100":
			coordinates == "1100"
		if coordinates == "101":
			coordinates == "1101"
	if "The End..." in arc[coordinates]:
		return 0
	return None
def main():
	print("Welcome to the Interactive Fiction of Angelic Earthling!")
	functions.toContinue()
	print("Any word that begins with Y is a Yes; any word that begins with N is a No; returning nothing pushes you back; returning any other word does random selection.\nHit return to progress to the next line in a paragraph until you reach an interactive question.")
	functions.toContinue()
	story = novel_of()
	if story == 0:
		print("The following saga is yet to be produced.")
		functions.toLoop()
	else:
		print("You have hit an end which shall not be continued...therefore, you lost.\nTry again with a new campaign if you will.")
		functions.toLoop()
while True:
	main()