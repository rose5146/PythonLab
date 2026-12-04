import csv

data = [
    {"Name": "Anu", "Age": 20, "City": "Kochi"},
    {"Name": "Bob", "Age": 21, "City": "Kollam"},
    {"Name": "Cat", "Age": 19, "City": "Thrissur"}
]

f = open("output.csv", "w", newline="")
writer = csv.DictWriter(f, fieldnames=["Name", "Age", "City"])

writer.writeheader()
writer.writerows(data)
f.close()

print("Contents of output.csv:")

f = open("output.csv", "r")
for row in csv.reader(f):
    print(row)
f.close()
