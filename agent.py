# agent.py - Mon premier agent IA
print("🤖 Bonjour ! Je suis votre agent IA")
print("Que voulez-vous faire ?")
print("1. Calculer")
print("2. Parler")
print("3. Quitter")

choix = input("Votre choix : ")

if choix == "1":
    nombre = input("Donnez un nombre : ")
    print(f"Le double est : {int(nombre) * 2}")
elif choix == "2":
    print("Bonjour humain ! Comment allez-vous ?")
else:
    print("Au revoir !")
