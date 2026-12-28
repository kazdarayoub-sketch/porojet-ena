article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantité : "))
remise_pourcentage = float(input("Remise en % : "))

total = prix * quantite
remise = total * remise_pourcentage/100
montant_payant = total - remise
print(f"Total   : {total:.2f} DHs")
print(f"Remise  : {remise:.2f} DHs")
print(f"montant_payant : {montant_payant:.2f} DHs  ")
