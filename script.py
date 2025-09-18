import random


def creer_damier():
    damier = []
    for i in range(7):  
        ligne = [' '] * 7  # Creer une ligne avec 7 cases vides
        damier.append(ligne)  # Ajouter la ligne a  la grille
    
    # Placer les molecules et les bacteries
    molecules(damier)
    bacteries(damier)
    
    return damier

def bacteries(damier):
    # Placer une bacterie 'B' au centre (position 3, 3) et lui donner 3 vies
    damier[3][3] = 'B'
    
    # Creer un dictionnaire pour les bacteries avec leur position (cle) et leurs points de vie (valeur)
    bacteries = {(3, 3): 3}
    
    return bacteries

def molecules(damier):
    # Placer les molecules M1, M2 et M3 sur la dernière ligne
    derniere_ligne = damier[-1]  # Dernière ligne (index 6)
    
    # Calculer la position du centre
    milieu = len(derniere_ligne) // 2
    
    # Placer les molecules
    derniere_ligne[milieu - 1] = "M1"  # Molecule 1 a  gauche du centre
    derniere_ligne[milieu] = "M2"      # Molecule 2 au centre
    derniere_ligne[milieu + 1] = "M3"  # Molecule 3 a  droite du centre
    
    return damier

def trouver_position_molecule(damier, molecule):
    """
    Trouve la position d'une molecule dans la grille.
    :param damier: la grille du jeu
    :param molecule: la molecule a  chercher (M1, M2, M3)
    :return: la position de la molecule (x, y), ou None si la molecule n'est pas trouvee
    """
    for x in range(7):
        for y in range(7):
            if damier[x][y] == molecule:
                return x, y
    return None



def deplacer_molecule(damier, molecule, bacteries_dict):
    """
    Deplace la molecule dans la direction choisie par le joueur.
    :param damier: la grille du jeu
    :param molecule: la molecule a  deplacer (M1, M2, M3)
    :param direction: la direction dans laquelle deplacer la molecule ('h', 'b', 'g', 'd')
    """
    # Trouver la position actuelle de la molecule
    position = trouver_position_molecule(damier, molecule)
    if position:
        x, y = position  # Recuperer les coordonnees de la molecule

    choix = {'h': (-1, 0), 'b': (1, 0), 'g': (0, -1), 'd': (0, 1)} # Directions possibles : haut, bas, gauche, droite

    # Initialisation du choix de l'utilisateur
    direction = input("Où veux-tu déplacer la molécule ? (h = haut, b = bas, g = gauche, d = droite) : ")

    while True:  # Boucle jusqu'à un déplacement valide
        if direction not in choix:
            direction = input("Direction invalide. Utilisez 'h', 'b', 'g' ou 'd' : ")
            continue

        dx, dy = choix[direction]
        new_x, new_y = x + dx, y + dy

        if 0 <= new_x < len(damier) and 0 <= new_y < len(damier[0]):  # Vérifie les limites
            if damier[new_x][new_y] not in ["M1", "M2", "M3"]:  # Case vide ou bactérie
                if damier[new_x][new_y] == 'B':  # Si c'est une bactérie
                    bacteries_dict.pop((new_x, new_y), None)

                # Mettre à jour le damier
                damier[new_x][new_y] = molecule
                damier[x][y] = ' '  # Ancienne case vide
                return damier, bacteries_dict
            
            else:
                print("La case est occupée par une molécule. Choisissez une autre direction.")
        else:
            print("Déplacement impossible, hors des limites du damier.")
        
        # Redemander une direction
        direction = input("Entrez une nouvelle direction (h, b, g, d) : ")
       

def dedoubler_bacterie(damier, bacteries_dict, molecule_choisie):
    """
    Fonction pour dedoubler une bacterie si possible.
    :param damier: la grille du jeu
    :param bacteries_dict: le dictionnaire des bacteries avec leurs positions et vies
    """
    two_case = [(-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (-1, 1), (1, -1), (1, 1)] # Localisations susceptibles d'appliquer une duplication si une bactérie y est présente

    #c_bacteries_dict = bacteries_dict.copy() # Creer un copie pour ne pas itérer le dictionnaire lors du parcours des elements

    #for position in c_bacteries_dict.keys():  # Parcours du dictionnaire des bacteries
    #    x, y = position  # Recuperer la position actuelle de la bacterie
    position_molecule = trouver_position_molecule(damier, molecule_choisie)
        
    if position_molecule:
        x, y = position_molecule

        for dx, dy in two_case:
            mol_x, mol_y = x + dx, y + dy  # Coordonnées potentielles a partir de "two_case"
            if 0 <= mol_x < 7 and 0 <= mol_y < 7:
                if damier[mol_x][mol_y] != "B": # Si pas de presence d'une bactérie, on passe aux prochaines coordonnées
                    continue

        # Verifier les cases adjacentes autour de la bacterie (haut, bas, gauche, droite)
                else:
                    positions_possibles = []
            
                    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:  # Verification des cases
                        nx, ny = mol_x + dx, mol_y + dy  # Calculer la nouvelle position
                        
                        if 0 <= nx < 7 and 0 <= ny < 7:  # Verifier que la nouvelle position est dans le damier
                            if damier[nx][ny] == ' ':  # Si la case est vide
                                positions_possibles.append((nx, ny))  # Ajouter cette position a  la liste des positions possibles
                    
                    # Si une position libre est trouvee, creer une nouvelle bacterie
                    if len(positions_possibles) > 0:
                        nouvelle_position = random.choice(positions_possibles)  # Choisir une position libre au hasard

                    # Sinon, on en choisi une aléatoirement sur le damier
                    else:
                        toutes_les_cases_libres = []
                        for nx in range(len(damier)): # Ajout de toutes les cases libres du damier
                            for ny in range(len(damier[nx])):
                                if damier[nx][ny] == ' ':
                                    toutes_les_cases_libres.append((nx, ny))

                        nouvelle_position = random.choice(toutes_les_cases_libres) # On en selectionne une aleatoirement

                    damier[nouvelle_position[0]][nouvelle_position[1]] = 'C'  # Placer la nouvelle bacterie sur le damier, 'C' pour pas repasser dans la boucle
                    bacteries_dict[nouvelle_position] = 3  # Ajouter la nouvelle bacterie au dictionnaire avec 3 vies

    for x in range(len(damier)): # Reajustement des noms sur le damier
        for y in range(len(damier[x])):
            if damier[x][y] == 'C':        
                damier[x][y] = 'B'

    return damier, bacteries_dict   

def affaiblir_bacteries(damier, bacteries_dict, molecule_choisie):
    """
    Fonction pour affaiblir les bacteries se trouvant a  1 case de distance d'une molecule.
    :param damier: la grille du jeu
    :param bacteries_dict: le dictionnaire des bacteries avec leurs positions et vies
    """

    position_molecule = trouver_position_molecule(damier, molecule_choisie)
        
    if position_molecule:
        mol_x, mol_y = position_molecule
            
        # Verifier les 4 cases adjacentes (haut, bas, gauche, droite)
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = mol_x + dx, mol_y + dy  # Calculer les nouvelles coordonnees adjacentes
                
            # Verifier si la position est dans les limites du damier
            if 0 <= nx < 7 and 0 <= ny < 7:
                # Si une bacterie est presente a  cette position
                if damier[nx][ny] == 'B' and (nx, ny) in bacteries_dict:
                    # Reduire une vie de la bacterie
                    if bacteries_dict[(nx, ny)] > 1:
                        bacteries_dict[(nx, ny)] -= 1
                    else:
                        damier[nx][ny] = ' '  # Retirer la bacterie du damier (morte)
                        bacteries_dict.pop((nx, ny))  # Supprimer la bacterie du dictionnaire

    return damier, bacteries_dict



# Fonction pour afficher le damier
def affichage_damier(damier):
    for ligne in damier:
        print("--" * (len(ligne) * 3))  # Affichage de la ligne horizontale
        for element in ligne:
            print(f" {element:^3} ", end="|")  # Affichage centre des elements dans chaque case
        print()
    print("--" * (len(damier[0]) * 3))  # Dernière ligne horizontale



def verifier_victoire_ou_defaite(bacteries_dict):
    """
    Verifie l'etat du jeu en fonction des vies des bacteries.
    :param bacteries_dict: le dictionnaire des bacteries avec leurs positions et vies
    :return: Un message indiquant l'etat du jeu
    """
    # Calculer la somme des vies de toutes les bacteries
    total_vies = sum(bacteries_dict.values())
    print(f"Compteur bactéries : {total_vies}")
    print(" " * 50)

    # Verifier les conditions de victoire ou de defaite
    if total_vies >= 42:
        return "Defaite ! Vous avez perdu la partie, les bacteries sont trop nombreuses !"
    elif total_vies == 0:
        return "Victoire ! Vous avez elimine toutes les bacteries, vous avez gagne !"
    else:
        return None  # Aucune victoire ou defaite, la partie continue


def jeu():
    # Creation du damier
    damier = creer_damier()
    bacteries_dict = bacteries(damier)
    
    while True:
        # Afficher le damier
        affichage_damier(damier)
        
        # Demander au joueur de choisir la molecule a  deplacer
        molecule_choisie = input("Choisis la molecule a deplacer (M1, M2, M3) ou 'q' pour quitter : ")
        
        if molecule_choisie == 'q':  # Option pour quitter le jeu
            print("Fin du jeu.")
            break
        
        # Verifier si la molecule choisie est valide
        if molecule_choisie not in ['M1', 'M2', 'M3']:
            print("Molecule invalide. Choisissez M1, M2, ou M3.")
            continue
        
        # Demander la direction de deplacement
        while True:
            # Deplacer la molecule
            deplacer_molecule(damier, molecule_choisie, bacteries_dict)
            dedoubler_bacterie(damier, bacteries_dict, molecule_choisie)
            affaiblir_bacteries(damier, bacteries_dict, molecule_choisie)
            print(" " * 50)
            print("-" * 42)
            print("Tour suivant !")
            print(" " * 50)
            break
        
        # Afficher le damier après deplacement
        #affichage_damier(damier)
        resultat = verifier_victoire_ou_defaite(bacteries_dict)
        if resultat:
            affichage_damier(damier)
            print(resultat)# Afficher le message de victoire ou defaite
            break 


# Lancer le jeu
print("""                               
      
                                        Bienvenue dans PyVir !
      
PyVir est un jeu interactif qui a pour but d'éliminer toutes les bacteries presentent dans la cellule avant que celle-ci soit contaminee !
      
                                        Voici les règles du jeu:
      
    Vous disposez de 3 molecules. A chaque tour, vous pouvez en deplacer une au niveau de ses cases adjacentes.
Si vous vous trouvez a deux cases d'une bacterie, celle-ci se duplique. A une case, elle perd une vie. Enfin, si vous occupez la place de la bacterie, celle-ci meurt.
Chaque nouvelle bacterie possede 3 vies.
Si vous tuez toutes les bacteries, vous gagnez. Si au contraire elles ont un score de 42 vies minimum, vous perdez.

                                        A vous de jouer ! 
      
      
      """)
jeu()
