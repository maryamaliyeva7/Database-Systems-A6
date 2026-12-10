import sys
data=sys.stdin.read().split()
operations=[]
transaction=-1

for part in data:
    if part=="T":
        transaction += 1
    else:
        time, operation= part.split(",")
        action, item= operation.split("(")
        item = item[:-1]

        operations.append((int(time), transaction, action, item))

n = transaction + 1