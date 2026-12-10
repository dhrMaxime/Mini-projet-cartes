#Programmation en Python
#Votre programme devra permettre de :

#Générer un paquet de 52 cartes différentes.

#Mélanger le paquet de cartes.

#Distribuer les cartes équitablement entre deux joueurs.

#Jouer un tour et déterminer son gagnant.

#Gérer les situations d'égalité.

#Enchaîner les tours de jeu.

#Déterminer le gagnant de la partie.

#L'utilisateur devra pouvoir lancer une partie et suivre son déroulement depuis la console.

#Vous êtes libres de choisir l'organisation de votre programme, à condition de respecter les principes de la programmation 
# orientée objet.

#Aucune interface graphique n'est demandée.

import random
import time

class Carte:
    def __init__(self, couleur, valeur):
        self.couleur = couleur
        self.valeur = valeur

    def afficher_carte(self):
        # Logique pour afficher la carte 
        print(f"{self.valeur} de {self.couleur}")
        

    def comparer_carte(self, autre_carte):
        # Logique pour comparer deux cartes
        return self.valeur > autre_carte.valeur

class Joueur:
    def __init__(self, nom, carte_tiree=None):
        self.nom = nom
        self.carte_tiree = carte_tiree

    def tirer_carte(self, jeu_de_cartes):
        # Logique pour tirer une carte du jeu de cartes
        if jeu_de_cartes.cartes:
            self.carte_tiree = jeu_de_cartes.cartes.pop()
        
        
    def afficher_carte_tiree(self):
        # Logique pour afficher la carte tirée par le joueur
        if self.carte_tiree:
            self.carte_tiree.afficher_carte()

class JeuDeCartes:
    def __init__(self):
        self.cartes = self.generer_paquet()

    def generer_paquet(self):
        # Logique pour générer un paquet de 52 cartes
        couleurs = ['Coeur', 'Carreau', 'Trèfle', 'Pique']
        valeurs = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Valet', 'Dame', 'Roi', 'As']
        return [Carte(couleur, valeur) for couleur in couleurs for valeur in valeurs]

    def melanger_cartes(self):
        # Logique pour mélanger les cartes
        random.shuffle(self.cartes)
        

    def distribuer_carte(self, joueur):
        # Logique pour distribuer une carte à un joueur
        if self.cartes:
            joueur.carte_tiree = self.cartes.pop()
        

class Partie:
    def __init__(self, joueur1, joueur2):
        self.joueur1 = joueur1
        self.joueur2 = joueur2
        self.jeu_de_cartes = JeuDeCartes()

    def jouer_tour(self):
        # Logique pour jouer un tour et déterminer le gagnant
        self.joueur1.tirer_carte(self.jeu_de_cartes)
        self.joueur2.tirer_carte(self.jeu_de_cartes)

    
    def gerer_egalite(self):
        # Logique pour gérer les situations d'égalité
        print("Égalité ! Les joueurs tirent une nouvelle carte.")
        self.joueur1.tirer_carte(self.jeu_de_cartes)
        self.joueur2.tirer_carte(self.jeu_de_cartes)
        if carte1 := self.joueur1.carte_tiree and carte2 := self.joueur2.carte_tiree:
            if carte1.comparer_carte(carte2):
                return self.joueur1
            elif carte2.comparer_carte(carte1):
                return self.joueur2
            else:
                return None  # Nouvelle égalité
        

        
    def determiner_gagnant(self):
        # Logique pour déterminer le gagnant de la partie
        if self.joueur1.carte_tiree and self.joueur2.carte_tiree:
            if self.joueur1.carte_tiree.comparer_carte(self.joueur2.carte_tiree):
                return self.joueur1
            elif self.joueur2.carte_tiree.comparer_carte(self.joueur1.carte_tiree):
                return self.joueur2
            else:
                return None  # Égalité
        

