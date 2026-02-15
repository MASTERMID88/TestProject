print("=== station - penurie de carburant ===")

station = {"nom":"Total Sogniko", "Stock":500,"prix":900}
print("Station : ",station["nom"])
print("Stock initial : ",station["Stock"], "L")
print("----------------------------------------------------")

ventes = []

for i in range(1,6):
    print("Client",i)
    demande = int(input("Litres demandes :"))
    
    if demande <= station["Stock"]:
        station["Stock"] -= demande
        montant = demande * station["prix"]
        ventes.append({"client": i, "litres": demande,"montant":montant})
        print("Servi ! Stock restant : ", station["Stock"])
    else:
        print("Stock insuffisant .")

    print("------------------------------------------------")
    
total = 0
for v in ventes:
        total += v["montant"]
print("=== RAPPORT===")
print("Clients servis : ",len(ventes))
print("Recette :", total, "FCFA")
print("Stock final : ", station["Stock"], "L")