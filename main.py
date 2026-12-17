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
        
        """Retourne une chaîne de caractères lisible représentant la carte (ex: 'As de Coeur')"""
        nom_cartes_spéciaux = {
            1: "As",
            11: "Valet",
            12: "Dame",
            13: "Roi",
        }

        # Utilise le nom spécial si la valeur est dans le dictionnaire, sinon convertit le chiffre en texte
        nom_valeur = nom_cartes_spéciaux.get(self.valeur, str(self.valeur))
        return f"{nom_valeur} de {self.couleur}"
        

    def comparer_carte(self, autre_carte):
        """
        Compare la force de la carte actuelle avec une autre carte
        Retourne :
         1 si la carte actuelle gagne,
        -1 si l'autre carte gagne,
         0 en cas d'égalité
        """
        if self.carte_force() > autre_carte.carte_force():
            return 1
        elif self.carte_force() < autre_carte.carte_force():
            return -1
        else:
            return 0



class JeuDeCartes:
    def __init__(self):
        """Initialise un paquet vide puis génère immédiatement les 52 cartes"""
        self.cartes = []
        self.generer_jeu()

    def generer_jeu(self):
        """Génère les 52 cartes uniques (4 couleurs x 13 valeurs)"""
        couleurs = ["Coeur", "Carreau", "Trèfle", "Pique"]
        self.cartes = []
        for couleur in couleurs:
            for valeur in range(1, 14):     # De 1 (As) à 13 (Roi) inclus
                nouvelle_carte = Carte(couleur, valeur)
                self.cartes.append(nouvelle_carte)

    def melanger_cartes(self):
        random.shuffle(self.cartes)

    def distribuer_cartes(self):
        """Retire et retourne une carte du paquet, ou None si le paquet est vide."""
        if len(self.cartes) > 0:
            return self.cartes.pop()
        return None

    def distribuer_cartes_joueurs(self, joueur1, joueur2):
        while len(self.cartes) > 0:
            joueur1.ajouter_carte(self.distribuer_cartes())
            if len(self.cartes) > 0:
                joueur2.ajouter_carte(self.distribuer_cartes())



class Joueur:
    """
    Représente un joueur et gère ses cartes à l'aide de deux piles :
    - paquet_cartes : la main principale (pioche)
    - tas_gagne : les plis remportés (défausse), mélangés et recyclés quand la main est vide
    """

    def __init__(self, nom):
        self.nom = nom
        self.paquet_cartes = []     # Main principale dans laquelle le joueur pioche
        self.tas_gagne = []         # Tas des cartes remportées en attente d'être recyclé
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
        """Ajoute l'ensemble des cartes d'un pli remporté dans le tas gagné"""
        for carte in liste_cartes:
            if carte is not None:
                self.tas_gagne.append(carte)    

    def afficher_carte_tiree(self):
        """Affiche dans la console la dernière carte jouée par le joueur."""
        if self.cartes_tiree is not None:
            print(f"{self.nom} joue : {self.cartes_tiree.afficher_carte()}")
        else:
            print(f"{self.nom} n'a plus de carte à jouer.")

    def a_des_cartes(self):
        return self.nombre_cartes() > 0

    def nombre_cartes(self):
        return len(self.paquet_cartes) + len(self.tas_gagne)



class Partie:
    """Déroulement complet d'une partie de bataille entre deux joueurs"""

    def __init__(self, nom_joueur1, nom_joueur2):
        self.joueur1 = Joueur(nom_joueur1)
        self.joueur2 = Joueur(nom_joueur2)
        self.jeu = JeuDeCartes()
        self.tapis = []         # Zone temporaire stockant les cartes posées durant le tour
        self.nombre_tours = 0
        self.mode_auto = False

    def debut_partie(self):
        """Mélange le jeu, distribue les cartes et enchaîne les tours jusqu'à ce qu'un joueur perde"""
        print("=== DEBUT DE LA PARTIE ===")
        self.jeu.melanger_cartes()
        self.jeu.distribuer_cartes_joueurs(self.joueur1, self.joueur2)
        print(f"Distribution terminée : {self.joueur1.nom} ({self.joueur1.nombre_cartes()} cartes) vs "
              f"{self.joueur2.nom} ({self.joueur2.nombre_cartes()} cartes).\n")

        # Boucle principale : continue tant que les deux joueurs ont des cartes
        while self.joueur1.a_des_cartes() and self.joueur2.a_des_cartes():
            if not self.mode_auto:
                choix = input("Entrée = tour suivant | 'a' = mode auto | 'q' = quitter : ")
                if choix.lower() == "a":
                    self.mode_auto = True
                elif choix.lower() == "q":
                    print("Partie interrompue par l'utilisateur.")
                    return  # Arrête immédiatement la partie

            # Si l'utilisateur a quitté pendant une égalité dans jouer_tour(), on arrête aussi
            continuer = self.jouer_tour()
            if not continuer:
                print("Partie interrompue par l'utilisateur.")
                return

        self.determiner_gagnant()

    def jouer_tour(self):
        self.nombre_tours += 1
        self.tapis = [] # Réinitialise le tapis au début de chaque tour
        print(f"=== Tour {self.nombre_tours} ===")

        egalite = True
        while egalite:
            # Cas limite : si un joueur n'a plus aucune carte pour départager une égalité,
            # l'adversaire récupère le tapis afin de conserver les 52 cartes en jeu.
            if not self.joueur1.a_des_cartes() or not self.joueur2.a_des_cartes():
                print("Un joueur n'a plus assez de cartes pour départager l'égalité dans ce tour.")
                if self.joueur1.a_des_cartes():
                    self.joueur1.ajouter_pli(self.tapis)
                else:
                    self.joueur2.ajouter_pli(self.tapis)
                self.tapis = []
                break

            # Chaque joueur tire une carte et la pose sur le tapis
            carte1 = self.joueur1.tirer_carte()
            carte2 = self.joueur2.tirer_carte()
            self.tapis.append(carte1)
            self.tapis.append(carte2)

            self.joueur1.afficher_carte_tiree()
            self.joueur2.afficher_carte_tiree()

            # Comparaison des deux cartes posées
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
                # En cas d'égalité la boucle continue et les nouvelles cartes s'ajoutent au tapis
                print("-> ÉGALITÉ ! Bataille : chaque joueur retire une carte...")
                # Pause pendant la bataille avec possibilité d'auto ou de quitter
                if not self.mode_auto:
                    choix = input("Entrée = tirer la carte de bataille | 'a' = mode auto | 'q' = quitter : ")
                    if choix.lower() == "a":
                        self.mode_auto = True
                    elif choix.lower() == "q":
                        return False  # Préviens debut_partie() d'arrêter tout

        # Affichage du bilan des cartes (total et main et tas gagné) à la fin du tour
        print(f"Score : {self.joueur1.nom} = {self.joueur1.nombre_cartes()} "
            f"(main: {len(self.joueur1.paquet_cartes)}, tas: {len(self.joueur1.tas_gagne)}) | "
            f"{self.joueur2.nom} = {self.joueur2.nombre_cartes()} "
            f"(main: {len(self.joueur2.paquet_cartes)}, tas: {len(self.joueur2.tas_gagne)})\n")
        return True  # Indique que le tour s'est terminé normalement

    def determiner_gagnant(self):
        """Vérifie la conservation des 52 cartes et affiche le vainqueur de la partie."""
        print("=== FIN DE LA PARTIE ===")
        total_cartes = self.joueur1.nombre_cartes() + self.joueur2.nombre_cartes()
        print(f"Vérification du total des cartes : {total_cartes} cartes ( / 52).")

        if self.joueur1.nombre_cartes() > self.joueur2.nombre_cartes():
            print(f"Le gagnant est {self.joueur1.nom} en {self.nombre_tours} tours !")
        elif self.joueur2.nombre_cartes() > self.joueur1.nombre_cartes():
            print(f"Le gagnant est {self.joueur2.nom} en {self.nombre_tours} tours !")  
        


# Point d'entrée du programme
if __name__ == "__main__":
    partie = Partie("Joueur1", "Joueur2")
    partie.debut_partie()
