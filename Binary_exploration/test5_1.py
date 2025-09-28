data = input("Enter list of numbers: ")
numbers = data.split()
numbers = [int(i) for i in numbers]

def seqsearch(nbrs, tgt):
    for i in range(0, len(nbrs)):
        if (tgt == nbrs[i]):
            return i
    return -1

target = int(input("Enter the number to find: "))
idx = seqsearch(numbers, target)
print("Target:", target, "Index:", seqsearch(numbers, target))


scoredb = [ {'Name':'Lee', 'Score':30},
    {'Name':'Kim', 'Score':40},
    {'Name':'Park', 'Score':50},
    {'Name':'Choi', 'Score':90} ]

def findScoreDB(scdb, keyname):
    for i in range(0, len(scdb)):
        if (keyname == scdb[i]['Name']):
            return i
    return -1

name = input("Enter name: ")
idx_ = findScoreDB(scoredb, name)
if idx_ >= 0:
    print(scoredb[idx_])
else:
    print("No Such Name")
