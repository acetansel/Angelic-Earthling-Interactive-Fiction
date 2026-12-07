	
while True:
	if input("Listing or Lining? ").strip().lower() == "listing":
		open("lines.txt", "w", encoding = "utf-8").write(str(filetoOneVarList(open("story.txt", "r", encoding = "utf-8"))))
	else:
		lineCreator()
