import random

class Carte:
    def __init__(self, couleur, valeur):
        self.couleur = couleur
        self.valeur = valeur

    def carte_force(self):
        if self.valeur == 1:
            return 14
        return self.valeur

    def afficher_carte(self):
        
        nom_cartes_spéciaux = {
            1: "As",
            11: "Valet",
            12: "Dame",
            13: "Roi",
        }
        nom_valeur = nom_cartes_spéciaux.get(self.valeur, str(self.valeur))
        return f"{nom_valeur} de {self.couleur}"
        

    def comparer_carte(self, autre_carte):
        if self.carte_force() > autre_carte.carte_force():
            return 1
        elif self.carte_force() < autre_carte.carte_force():
            return -1
        else:
            return 0


class JeuDeCartes:
    def __init__(self):
        self.cartes = []
        self.generer_jeu()

    def generer_jeu(self):
        couleurs = ["Coeur", "Carreau", "Trèfle", "Pique"]
        self.cartes = []
        for couleur in couleurs:
            for valeur in range(1, 14):
                nouvelle_carte = Carte(couleur, valeur)
                self.cartes.append(nouvelle_carte)

    def melanger_cartes(self):
        random.shuffle(self.cartes)

    def distribuer_cartes(self):
        if len(self.cartes) > 0:
            return self.cartes.pop()
        return None

    def distribuer_cartes_joueurs(self, joueur1, joueur2):
        while len(self.cartes) > 0:
            jouer1.ajouter_carte(self.distribuer_cartes())
            if len(self.cartes) > 0:
                joueur2.ajouter_carte(self.distribuer_cartes())
