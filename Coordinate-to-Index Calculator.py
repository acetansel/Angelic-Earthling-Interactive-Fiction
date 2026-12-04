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
def main():
		print(determining(input().strip(",").strip()))
while True:
	main()