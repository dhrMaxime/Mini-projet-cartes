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
            joueur1.ajouter_carte(self.distribuer_cartes())
            if len(self.cartes) > 0:
                joueur2.ajouter_carte(self.distribuer_cartes())


class Joueur:
    def __init__(self, nom):
        self.nom = nom
        self.paquet_cartes = []
        self.tas_gagnee = []
        self.cartes_tiree = None

    def recycler_tas(self):
        if len(self.tas_gagne) > 0:
            print(f"{self.nom} n'a plus de cartes en main : il mélange son tas gagné ({len(self.tas_gagne)} cartes) !")
            random.shuffle(self.tas_gagne)
            self.paquet_cartes = self.tas_gagne
            self.tas_gagne = []

    def tirer_carte(self):
        if len(self.paquet_cartes) == 0:
            self.recycler_tas()
        
        if len(self.paquet_cartes) > 0:
            self.cartes_tiree = self.paquet_cartes.pop(0)
            return self.cartes_tiree
        
        self.cartes_tiree = None
        return None

    def ajouter_carte(self, carte):
        if carte is not None:
            self.paquet_cartes.append(carte)
    
    def ajouter_pli(self, liste_cartes):
        for carte in liste_cartes:
            if carte is not None:
                self.tas_gagne.append(carte)    

    def afficher_carte_tiree(self):
        if self.cartes_tiree is not None:
            print(f"{self.nom} joue : {self.cartes_tiree.afficher_carte()}")
        else:
            print(f"{self.nom} n'a plus de carte à jouer.")

    def a_des_cartes(self):
        return self.nombre_carte() > 0

    def nombre_cartes(self):
        return len(self.paquet_cartes) + len(self.tas_gagne)


class Partie:
    def __init__(self, nom_joueur1, nom_joueur2):
        self.joueur1 = Joueur(nom_joueur1)
        self.joueur2 = Joueur(nom_joueur2)
        self.jeu = JeuDeCartes()
        self.tapis = []
        self.nombre_tours = 0

    def debut_partie(self):
        print("=== DEBUT DE LA PARTIE ===")
        self.jeu.melanger_cartes()
        self.jeu.distribuer_cartes_joueurs(self.joueur1, self.joueur2)
        print(f"Distribution terminée : {self.joueur1.nom} ({self.joueur1.nombre_cartes()} cartes) vs "
              f"{self.joueur2.nom} ({self.joueur2.nombre_cartes()} cartes).\n")

        while self.joueur1.a_des_cartes() and self.joueur2.a_des_cartes() and self.nombre_tours < 1000:
            self.jouer_tour()

        self.determiner_gagnant()

    def jouer_tour(self):
        self.nombre_tours += 1
        self.tapis = []
        print(f"=== Tour {self.nombre_tours} ===")

        egalite = True
        while egalite:
            if not self.joueur1.a_des_cartes() or not self.joueur2.a_des_cartes():
                print("Un joueur n'a plus assez de cartes pour départager l'égalité dans ce tour.")
                if self.joueur1.a_des_cartes():
                    self.joueur1.ajouter_pli(self.tapis)
                else:
                    self.joueur2.ajouter_pli(self.tapis)
                self.tapis = []
                break

            carte1 = self.joueur1.tirer_carte()
            carte2 = self.joueur2.tirer_carte()
            self.tapis.append(carte1)
            self.tapis.append(carte2)

            self.joueur1.afficher_carte_tiree()
            self.joueur2.afficher_carte_tiree()

            resultat = carte1.comparer_carte(carte2)

            if resultat == 1:
                print(f"-> {self.joueur1.nom} remporte le pli ({len(self.tapis)} cartes) !")
                self.joueur1.ajouter_pli(self.tapis)
                egalite = False
            elif resultat == -1:
                print(f"-> {self.joueur2.nom} remporte le pli ({len(self.tapis)} cartes) !")
                self.joueur2.ajouter_pli(self.tapis)
                egalite = False
            else:
                print("-> ÉGALITÉ ! Bataille : chaque joueur retire une carte...")

        
    print(f"Score : {self.joueur1.nom} = {self.joueur1.nombre_cartes()} "
            f"(main: {len(self.joueur1.paquet_cartes)}, tas: {len(self.joueur1.tas_gagne)}) | "
            f"{self.joueur2.nom} = {self.joueur2.nombre_cartes()} "
            f"(main: {len(self.joueur2.paquet_cartes)}, tas: {len(self.joueur2.tas_gagne)})\n")

    def determiner_gagnant(self):
        print("=== FIN DE LA PARTIE ===")
        total_cartes = self.joueur1.nombre_cartes() + self.joueur2.nombre_cartes()
        print(f"Vérification du total des cartes : {total_cartes} cartes ( / 52).")

        if self.joueur1.nombre_cartes() > self.joueur2.nombre_cartes():
            print(f"Le gagnant est {self.joueur1.nom} en {self.nombre_tours} tours !")
        elif self.joueur2.nombre_cartes() > self.joueur1.nombre_cartes():
            print(f"Le gagnant est {self.joueur2.nom} en {self.nombre_tours} tours !")  
        else:
            print("Match nul ! Limite de tours atteinte ou égalité parfaite.")



if __name__ == "__main__":
    partie = Partie("Joueur1", "Joueur2")
    partie.debut_partie()
