l = [0.01, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100, 200]
rf = {}

o = 2

while o == 2:
    x = input("Combien la personne a t'elle payé ? -->")
    try:
        x = int(float(x) * 100)
        o = 1
    except ValueError:
        print("Cette réponse n'est pas valide veuillez recommencer.\n")

o = 2

while o == 2:
    y = input("Combien l'objet originale a t-il couté ? -->")
    try:
        y = int(float(y) * 100)
        o = 1
    except ValueError:
        print("Cette réponse n'est pas valide veuillez recommencer.\n")

r = abs(y - x)

while r != 0:
    g = 0
    g = max([v for v in l if v * 100 <= r])
    r -= g * 100
    if (str(g)) in rf:
        rf[g] += 1
    else:
        rf[g] = 1

print(f"On peut rendre :\n")
for (i, j) in rf.items():
    if j > 1 and i > 2:
        print(f"\t{j} billets de {int(i)}€")
    elif j == 1 and i > 2:
        print(f"\t{j} billet de {int(i)}€")
    elif j > 1 and i < 5 and i > 0.5:
        print(f"\t{j} pièces de {int(i)}€")
    elif j == 1 and i < 5 and i > 0.5:
        print(f"\t{j} pièce de {int(i)}€")
    elif j > 1 and i < 1:
        print(f"\t{j} pièces de {int(i * 100)} centimes")
    elif j == 1 and i < 1 and i > 0.01:
        print(f"\t{j} pièce de {int(i * 100)} centimes")
    elif j > 1 and i == 0.01:
        print(f"\t{j} pièces de {int(i * 100)} centime")
    elif j == 1 and i == 0.01:
        print(f"\t{j} pièce de {int(i * 100)} centime")