a = input().split()
k = []
for i in a:
    s = sorted(i.lower())
    z = ''.join(s)
    k.append(z)

z = list(zip(k,a))
g = {}
for i in z:
    g.setdefault(i[0],[]).append(i[1])


d = []
for i,j in g.items():
    d.append(sorted(j))

z = sorted(d,key = lambda x: x[0])

for i in z:
    for j in i:
        print(j,end = ' ')
    print()
