#!/usr/bin/env python3
"""
AGENT IA SOPHISTIQUÉ - Version Professionnelle
Assistant IA intelligent avec multiples capacités
"""

import os
import json
import datetime
import math
import random
import platform
import sys
from time import sleep

class AgentIAAvance:
    def __init__(self):
        self.nom = "SophIA"
        self.version = "3.1.0"
        self.auteur = "Vous"
        self.historique = []
        self.charge_configuration()
        
    def charge_configuration(self):
        """Charge la configuration et les préférences"""
        self.config = {
            "langue": "fr",
            "theme": "clair",
            "apprentissage": True,
            "vitesse_parole": 1.0
        }
        
        # Essayer de charger une configuration existante
        try:
            if os.path.exists("config/agent_config.json"):
                with open("config/agent_config.json", "r") as f:
                    self.config.update(json.load(f))
        except:
            pass
    
    def affiche_banniere(self):
        """Affiche une bannière stylisée"""
        print("\n" + "═" * 60)
        print(" " * 20 + "🤖 AGENT IA INTELLIGENT")
        print("═" * 60)
        print(f"Nom: {self.nom} v{self.version}")
        print(f"Heure: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"Système: {platform.system()} {platform.release()}")
        print("═" * 60)
    
    def parle(self, message, vitesse=0.03):
        """Affiche un message avec effet de 'parole'"""
        print(f"\n{self.nom}: ", end="", flush=True)
        for char in message:
            print(char, end="", flush=True)
            sleep(vitesse)
        print()
    
    def apprend_nom_utilisateur(self):
        """Apprend et mémorise le nom de l'utilisateur"""
        if not hasattr(self, 'nom_utilisateur'):
            self.parle("Bonjour ! Je suis votre assistant IA intelligent.")
            self.parle("Comment dois-je vous appeler ?")
            nom = input("Vous: ").strip()
            
            if nom:
                self.nom_utilisateur = nom
                self.parle(f"Enchanté, {nom} ! Je suis {self.nom}.")
                self.parle("Je suis là pour vous aider avec diverses tâches.")
                self.enregistre_memoire(f"Nom utilisateur: {nom}")
            else:
                self.nom_utilisateur = "Cher utilisateur"
                self.parle("Je vous appellerai 'Cher utilisateur'.")
        else:
            self.parle(f"Content de vous revoir, {self.nom_utilisateur} !")
    
    def analyse_sentiment(self, texte):
        """Analyse simple du sentiment d'un texte"""
        mots_positifs = ["bon", "bien", "super", "génial", "parfait", "heureux", "content"]
        mots_negatifs = ["mauvais", "mal", "triste", "colère", "énervé", "probleme"]
        
        positif = sum(1 for mot in mots_positifs if mot in texte.lower())
        negatif = sum(1 for mot in mots_negatifs if mot in texte.lower())
        
        if positif > negatif:
            return "positif"
        elif negatif > positif:
            return "negatif"
        else:
            return "neutre"
    
    def assistant_mathematiques(self):
        """Assistant mathématique avancé"""
        self.parle("Mode Mathématiques Avancées activé !")
        
        while True:
            print("\n" + "─" * 40)
            print("🧮 CALCULATRICE INTELLIGENTE")
            print("─" * 40)
            print("1. Calcul simple (+, -, *, /)")
            print("2. Calcul scientifique (sin, cos, tan, log)")
            print("3. Statistiques (moyenne, médiane)")
            print("4. Conversion d'unités")
            print("5. Retour au menu principal")
            print("─" * 40)
            
            choix = input("Votre choix (1-5): ").strip()
            
            if choix == "1":
                expression = input("Entrez l'expression (ex: 2 + 3 * 4): ")
                try:
                    # Sécurité: n'utilisez pas eval en production!
                    resultat = eval(expression)
                    self.parle(f"Résultat: {resultat}")
                except:
                    self.parle("Expression invalide. Essayez à nouveau.")
            
            elif choix == "2":
                print("\n📐 Opérations scientifiques:")
                print("  sin(x), cos(x), tan(x)")
                print("  log(x), sqrt(x), pi")
                print("  exp(x), radians(x)")
                
                expression = input("Expression: ")
                try:
                    resultat = eval(expression, {"__builtins__": {}}, 
                                   {"sin": math.sin, "cos": math.cos, 
                                    "tan": math.tan, "log": math.log,
                                    "sqrt": math.sqrt, "pi": math.pi,
                                    "exp": math.exp, "radians": math.radians})
                    self.parle(f"Résultat: {resultat:.4f}")
                except:
                    self.parle("Calcul impossible.")
            
            elif choix == "3":
                nombres = input("Entrez des nombres séparés par des espaces: ")
                try:
                    liste = [float(n) for n in nombres.split()]
                    if liste:
                        moyenne = sum(liste) / len(liste)
                        liste_triee = sorted(liste)
                        n = len(liste_triee)
                        mediane = (liste_triee[n//2] if n % 2 != 0 else 
                                  (liste_triee[n//2 - 1] + liste_triee[n//2]) / 2)
                        
                        self.parle(f"Moyenne: {moyenne:.2f}")
                        self.parle(f"Médiane: {mediane:.2f}")
                        self.parle(f"Minimum: {min(liste):.2f}")
                        self.parle(f"Maximum: {max(liste):.2f}")
                except:
                    self.parle("Entrée invalide.")
            
            elif choix == "4":
                print("\n📏 Conversions disponibles:")
                print("1. Celsius ↔ Fahrenheit")
                print("2. Mètres ↔ Pieds")
                print("3. Kilomètres ↔ Miles")
                
                conv = input("Choix (1-3): ")
                if conv == "1":
                    temp = float(input("Température: "))
                    type_c = input("De (C/F): ").upper()
                    if type_c == "C":
                        f = (temp * 9/5) + 32
                        self.parle(f"{temp}°C = {f:.1f}°F")
                    else:
                        c = (temp - 32) * 5/9
                        self.parle(f"{temp}°F = {c:.1f}°C")
            
            elif choix == "5":
                break
    
    def assistant_ecriture(self):
        """Assistant d'écriture IA"""
        self.parle("Assistant d'Écriture Créative activé !")
        
        print("\n✍️  Que souhaitez-vous écrire ?")
        print("1. Email professionnel")
        print("2. Histoire courte")
        print("3. Poème")
        print("4. Article de blog")
        print("5. Retour")
        
        choix = input("Votre choix: ").strip()
        
        if choix == "1":
            destinataire = input("Destinataire: ")
            sujet = input("Sujet: ")
            ton = input("Ton (formel/informel): ")
            
            salutation = "Cher" if ton == "formel" else "Bonjour"
            formule = "Cordialement" if ton == "formel" else "Bien à vous"
            
            email = f"""
{salutation} {destinataire},

Je vous écrie concernant {sujet}.

[Contenu de votre message]

{formule},
{self.nom_utilisateur if hasattr(self, 'nom_utilisateur') else 'Vous'}
            """
            self.parle("Voici un modèle d'email :")
            print(email)
        
        elif choix == "2":
            theme = input("Thème de l'histoire: ")
            personnage = input("Nom du personnage: ")
            
            debut_histoire = [
                f"Il était une fois {personnage} qui rêvait de {theme}.",
                f"Un jour, alors que {personnage} marchait dans la forêt...",
                f"Soudain, {personnage} découvrit quelque chose d'extraordinaire.",
                f"Cette découverte allait changer sa vie à jamais."
            ]
            
            self.parle("Voici le début de votre histoire:")
            for ligne in debut_histoire:
                print(f"  {ligne}")
                sleep(0.5)
    
    def jeu_intelligent(self):
        """Jeu interactif avec IA"""
        self.parle("Mode Jeu Intelligent activé !")
        
        print("\n🎮 CHOIX DE JEU")
        print("1. Devine le nombre (IA vs Vous)")
        print("2. Pierre-Papier-Ciseaux")
        print("3. Quiz de connaissances")
        print("4. Retour")
        
        jeu = input("Votre choix: ").strip()
        
        if jeu == "1":
            self.parle("Je pense à un nombre entre 1 et 100...")
            nombre_secret = random.randint(1, 100)
            essais = 0
            
            while True:
                try:
                    guess = int(input("Votre proposition: "))
                    essais += 1
                    
                    if guess < nombre_secret:
                        self.parle("Plus grand !")
                    elif guess > nombre_secret:
                        self.parle("Plus petit !")
                    else:
                        self.parle(f"Bravo ! Trouvé en {essais} essais.")
                        break
                        
                    if essais >= 10:
                        self.parle(f"Indice: Le nombre est proche de {nombre_secret + random.randint(-5,5)}")
                        
                except ValueError:
                    self.parle("Entrez un nombre valide.")
        
        elif jeu == "2":
            choix = ["pierre", "papier", "ciseaux"]
            self.parle("Pierre, Papier, Ciseaux !")
            
            joueur = input("Votre choix (pierre/papier/ciseaux): ").lower()
            ia = random.choice(choix)
            
            self.parle(f"J'ai choisi: {ia}")
            
            if joueur == ia:
                self.parle("Égalité !")
            elif (joueur == "pierre" and ia == "ciseaux") or \
                 (joueur == "papier" and ia == "pierre") or \
                 (joueur == "ciseaux" and ia == "papier"):
                self.parle("Vous gagnez !")
            else:
                self.parle("Je gagne !")
    
    def analyse_systeme(self):
        """Analyse du système et performances"""
        self.parle("Analyse du système en cours...")
        sleep(1)
        
        print("\n" + "─" * 40)
        print("📊 ANALYSE SYSTÈME")
        print("─" * 40)
        print(f"Système: {platform.system()} {platform.release()}")
        print(f"Processeur: {platform.processor()}")
        print(f"Python: {platform.python_version()}")
        print(f"Répertoire: {os.getcwd()}")
        
        # Analyse des fichiers
        fichiers = os.listdir('.')
        py_files = [f for f in fichiers if f.endswith('.py')]
        
        print(f"Fichiers Python: {len(py_files)}")
        print(f"Total fichiers: {len(fichiers)}")
        
        # Utilisation mémoire (approximative)
        import psutil
        mem = psutil.virtual_memory()
        print(f"Mémoire utilisée: {mem.percent}%")
        print("─" * 40")
    
    def chatbot_conversation(self):
        """Chatbot conversationnel simple"""
        self.parle("Mode Conversation activé. Dites 'quitter' pour sortir.")
        
        reponses = {
            "bonjour": ["Bonjour !", "Salut !", "Hello !"],
            "comment ça va": ["Très bien, merci !", "Parfait ! Et vous ?"],
            "qui es-tu": [f"Je suis {self.nom}, votre assistant IA."],
            "heure": [f"Il est {datetime.datetime.now().strftime('%H:%M')}"],
            "date": [f"Nous sommes le {datetime.datetime.now().strftime('%d/%m/%Y')}"],
            "merci": ["De rien !", "Avec plaisir !", "Je suis là pour ça !"]
        }
        
        while True:
            message = input(f"{self.nom_utilisateur if hasattr(self, 'nom_utilisateur') else 'Vous'}: ").lower()
            
            if "quitter" in message:
                self.parle("Au revoir !")
                break
            
            # Analyse du sentiment
            sentiment = self.analyse_sentiment(message)
            self.parle(f"[Sentiment détecté: {sentiment}]")
            
            # Réponse adaptée
            reponse_trouvee = False
            for mot, reponses_list in reponses.items():
                if mot in message:
                    self.parle(random.choice(reponses_list))
                    reponse_trouvee = True
                    break
            
            if not reponse_trouvee:
                reponses_generiques = [
                    "Intéressant ! Pouvez-vous développer ?",
                    "Je vois. Que voulez-vous faire ?",
                    "C'est une bonne question !",
                    "Je ne suis pas sûr de comprendre. Pouvez-vous reformuler ?"
                ]
                self.parle(random.choice(reponses_generiques))
    
    def enregistre_memoire(self, evenement):
        """Enregistre un événement dans l'historique"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.historique.append(f"[{timestamp}] {evenement}")
        
        # Garder seulement les 100 derniers événements
        if len(self.historique) > 100:
            self.historique = self.historique[-100:]
    
    def sauvegarde_configuration(self):
        """Sauvegarde la configuration"""
        if not os.path.exists("config"):
            os.makedirs("config")
        
        with open("config/agent_config.json", "w") as f:
            json.dump(self.config, f, indent=2)
        
        with open("config/historique.json", "w") as f:
            json.dump(self.historique, f, indent=2)
        
        self.parle("Configuration sauvegardée.")
    
    def affiche_menu_principal(self):
        """Affiche le menu principal"""
        print("\n" + "═" * 60)
        print(" " * 15 + "📋 MENU PRINCIPAL - AGENT IA")
        print("═" * 60)
        print(f"👤 Utilisateur: {self.nom_utilisateur if hasattr(self, 'nom_utilisateur') else 'Non défini'}")
        print("═" * 60)
        print("1. 💬 Mode Conversation (Chatbot)")
        print("2. 🧮 Assistant Mathématique Avancé")
        print("3. ✍️  Assistant d'Écriture Créative")
        print("4. 🎮 Jeux Intelligents")
        print("5. 📊 Analyse du Système")
        print("6. ⚙️  Configuration & Paramètres")
        print("7. 📜 Voir l'Historique")
        print("8. 💾 Sauvegarder & Quitter")
        print("═" * 60)
    
    def menu_configuration(self):
        """Menu de configuration"""
        while True:
            print("\n" + "─" * 40)
            print("⚙️  CONFIGURATION")
            print("─" * 40)
            print(f"1. Langue: {self.config['langue']}")
            print(f"2. Thème: {self.config['theme']}")
            print(f"3. Apprentissage: {'Activé' if self.config['apprentissage'] else 'Désactivé'}")
            print(f"4. Vitesse parole: {self.config['vitesse_parole']}")
            print("5. Retour")
            print("─" * 40)
            
            choix = input("Option (1-5): ").strip()
            
            if choix == "1":
                self.config['langue'] = "en" if self.config['langue'] == "fr" else "fr"
                self.parle(f"Langue changée: {self.config['langue']}")
            elif choix == "2":
                self.config['theme'] = "sombre" if self.config['theme'] == "clair" else "clair"
                self.parle(f"Thème changé: {self.config['theme']}")
            elif choix == "3":
                self.config['apprentissage'] = not self.config['apprentissage']
                statut = "activé" if self.config['apprentissage'] else "désactivé"
                self.parle(f"Apprentissage {statut}")
            elif choix == "4":
                try:
                    vitesse = float(input("Nouvelle vitesse (0.1-1.0): "))
                    if 0.1 <= vitesse <= 1.0:
                        self.config['vitesse_parole'] = vitesse
                        self.parle(f"Vitesse ajustée: {vitesse}")
                except:
                    self.parle("Valeur invalide")
            elif choix == "5":
                break
    
    def lance(self):
        """Point d'entrée principal"""
        self.affiche_banniere()
        self.apprend_nom_utilisateur()
        
        try:
            while True:
                self.affiche_menu_principal()
                
                choix = input(f"\n{self.nom_utilisateur if hasattr(self, 'nom_utilisateur') else 'Utilisateur'}, votre choix (1-8): ").strip()
                
                if choix == "1":
                    self.chatbot_conversation()
                elif choix == "2":
                    self.assistant_mathematiques()
                elif choix == "3":
                    self.assistant_ecriture()
                elif choix == "4":
                    self.jeu_intelligent()
                elif choix == "5":
                    self.analyse_systeme()
                elif choix == "6":
                    self.menu_configuration()
                elif choix == "7":
                    print("\n📜 HISTORIQUE:")
                    for event in self.historique[-10:]:  # 10 derniers
                        print(f"  {event}")
                elif choix == "8":
                    self.sauvegarde_configuration()
                    self.parle(f"Au revoir {self.nom_utilisateur} ! À bientôt !")
                    break
                else:
                    self.parle("Choix invalide. Essayez à nouveau.")
        
        except KeyboardInterrupt:
            self.parle("\n\nInterruption détectée. Sauvegarde en cours...")
            self.sauvegarde_configuration()

# Point d'entrée
if __name__ == "__main__":
    agent = AgentIAAvance()
    agent.lance()
