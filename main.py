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



