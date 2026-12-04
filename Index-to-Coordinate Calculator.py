def reversing(index):
	sequence = [0]
	a = 0
	for i in range(1,200):
		a += 2 ** i
		sequence.append(a)
	coordLength = 0
	for n in range(len(sequence) - 1) :
		if int(index) > sequence[n] and not int(index) > sequence[n+1]:
			coordLength = n + 1
	possibilities = []
	import random
	while len(possibilities) < 2 ** coordLength:
		guessCoordinate = ""
		for i in range(coordLength):
			guessCoordinate += str(random.randint(0,1))
		if not guessCoordinate in possibilities:
			possibilities.append(guessCoordinate)
	for example in possibilities:
		guess = str(determining(example))
		if guess == index:
			return example
	return "Error 404"
def main():
		print(reversing(input()))
while True:
	main()