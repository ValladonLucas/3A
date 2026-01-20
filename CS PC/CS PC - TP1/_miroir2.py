import sys

for e in range(1, len(sys.argv)):
    for i in range(len(sys.argv[e])-1, -1, -1):
        print(sys.argv[e][i], end="")
    print(" ", end="")
print("")