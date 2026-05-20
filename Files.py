filename = "fileforpractice.txt"

with open(filename, "r", encoding="utf-8") as file:
    content = file.read()

print(content)


fhand = open('fileforpractice.txt')
count = 0
for line in fhand:
    count = count + 1
print('Line Count:', count)
fhand.close()

fhand = open('fileforpractice.txt')
inp = fhand.read()
print(len(inp))
fhand.close()

fhand = open('fileforpractice.txt')
for line in fhand:
    line = line.rstrip()
    # Skip 'uninteresting lines'
    if not line.startswith('From'):
        continue
    # Process our 'interesting' line
    print(line)

fout = open('fileforpractice.txt', 'w')
print(fout)


line1 = "This here's the wattle,writing to a file\n"
fout.write(line1)
fhand.close()
fout.close()    

