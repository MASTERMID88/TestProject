print("=== Tableau de bord carburant ===")

stations = []

n = int(input("Nombre de stations : "))
for i in range(n):
    print("Station", i + 1)
    nom = input("Nom : ")
    file = int(input("File d'attente : "))
    stock = int(input("stock (L) : "))
    stations.append({"nom": nom, "file": file, "stock": stock})
while True:
    print("\n1. Toutes les stations")
    print("2. Plus grande file")
    print("3.Plus oetit stock")
    print("0. Quitter")
    
    choix = input("Choix : ")
    if choix == "1":
        for s in stations:
            print(s["nom"], "-", s["file"], "veh.", "-", s[stock], "L")
    elif choix == "2":
        maxi = stations[0]
        for s in stations:
            if s["file"] > maxi["file"]:
                maxi = s
        print("File max :", maxi["nom"], maxi["file"])
    elif choix == "3":
        mini = stations[0]
        for s in stations:
            if s["stock"] < mini["stock"]:
                mini = s
        print("Stock min :", mini["nom"], mini["stock"])
    elif choix == "0":
        print("Fin du tableau de bord .")
        break
    else:
        print("Option invalide")