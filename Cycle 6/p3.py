lines = []
f=open("sample.txt", "r")
for line in f:
	lines.append(line.rstrip("\n"))
print(lines)
f.close
