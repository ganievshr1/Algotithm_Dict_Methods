with open('input.txt','r',encoding='utf-8',newline='') as file:
    rows = [line.split(';') for line in file.readlines()]

    a = {}
    for i in list(rows)[1:]:
        a.setdefault(i[1],[]).append(i[5])
    p = []
    for i,j in a.items():
        z = []
        for h in j:
            if float(h) > 90:
                z.append(h)
            if len(z) / len (j) == 1:
                p.append(i)

    p = sorted(p)

with open('output.txt', 'w', encoding='utf-8', newline='') as file1:
    for i in p:
        file1.write(i + '\n')

