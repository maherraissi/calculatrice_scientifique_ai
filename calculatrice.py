import mathematique

def operation():
    """
    Fonction principale qui lit les entrées utilisateur et effectue l'opération demandée.
    
    Demande à l'utilisateur :
    - valeur1 : le premier nombre
    - valeur2 : le deuxième nombre  
    - option : le type d'opération à effectuer
    
    Affiche le résultat de l'opération.
    """
    print("=== Calculatrice Modulaire ===")
    print("Options disponibles :")
    print("1. Addition")
    print("2. Soustraction") 
    print("3. Multiplication")
    print("4. Division")
    print("5. Puissance")
    
    try:
        # Lecture des entrées utilisateur
        valeur1 = float(input("Entrez le premier nombre : "))
        valeur2 = float(input("Entrez le deuxième nombre : "))
        
        print("\nChoisissez l'opération :")
        option = input("Entrez votre choix (addition/soustraction/multiplication/division/puissance) : ").lower().strip()
        
        # Appel de la fonction correspondante selon l'option choisie
        if option == "addition":
            resultat = mathematique.addition(valeur1, valeur2)
            print(f"\nRésultat : {valeur1} + {valeur2} = {resultat}")
            
        elif option == "soustraction":
            resultat = mathematique.soustraction(valeur1, valeur2)
            print(f"\nRésultat : {valeur1} - {valeur2} = {resultat}")
            
        elif option == "multiplication":
            resultat = mathematique.multiplication(valeur1, valeur2)
            print(f"\nRésultat : {valeur1} * {valeur2} = {resultat}")
            
        elif option == "division":
            resultat = mathematique.division(valeur1, valeur2)
            if isinstance(resultat, str):  # Si c'est un message d'erreur
                print(f"\n{resultat}")
            else:
                print(f"\nRésultat : {valeur1} / {valeur2} = {resultat}")
                
        elif option == "puissance":
            resultat = mathematique.puissance(valeur1, valeur2)
            print(f"\nRésultat : {valeur1} ^ {valeur2} = {resultat}")
            
        else:
            print("\nErreur : Opération non reconnue.")
            print("Veuillez choisir parmi : addition, soustraction, multiplication, division, puissance")
            
    except ValueError:
        print("\nErreur : Veuillez entrer des nombres valides.")
    except Exception as e:
        print(f"\nErreur inattendue : {e}")