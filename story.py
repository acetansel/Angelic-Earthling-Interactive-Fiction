def determining(key):
	if len(key) == 0:
		return 0
	minimum = 0
	for point in range (1, len(key)):
		minimum += 2 ** point
	shift = 1
	for index in range(1,len(key)+1):
		if key[-index] == "1":
			shift += 2 ** (index - 1)
	return minimum + shift
def rightPrinting(block):
	if "*n*" in block:
		scroll = block.split("*n*")
		print()
		for line in scroll[:-2]:
			print(line, end="")
			input()
		print()
	print(scroll[-1], end="  ")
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
	while determining(coordinates) < len(paragraph):
			paragraph = arc[determining(coordinates)]
			if paragraph == "":
				return None
			rightPrinting(paragraph)
			result = yes_no()
			if result == 1:
				coordinates += "1"
			elif result == 2:
				coordinates += "0"
			elif result == 3:
				coordinates += str(random.randint(0,1))
				while determining(coordinates) < len(paragraph) and arc[determining(coordinates)] == "":
					coordinates.pop()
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
	return None
def main():
	input("Any word that begins with Y is a Yes; any word that begins with N is a No; returning nothing pushes you back; returning any other word does random selection.\nThe printing will interlude between every line; return to proceed each time.\nAnd if this code repeats during the fiction run; you just transitioned from one story arc to the next.")
	novel_of()
	input("The following saga in question is yet to be produced.\nReturn to restart the previous saga. ")
while True:
	main()