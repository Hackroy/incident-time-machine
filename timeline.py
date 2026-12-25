with open("sample.log") as file:
    lines = file.read().splitlines()

for line in sorted(lines):
    print(line)