src = open("sample.txt", "r")
dest = open("odd_lines.txt", "w")

for num, line in enumerate(src, start=1):
    if num % 2 != 0:
        dest.write(line)

src.close()
dest.close()

print("Odd lines copied.")

f = open("odd_lines.txt", "r")
print(f.read())
f.close()
