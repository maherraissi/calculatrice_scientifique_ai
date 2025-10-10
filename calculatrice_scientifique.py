import mathematique

def operation_scientifique():
    """
    Fonction principale pour la calculatrice scientifique.
    
    Offre toutes les opérations de base plus les fonctions scientifiques avancées.
    """
    print("🔬 === CALCULATRICE SCIENTIFIQUE ===")
    print("\n📊 OPÉRATIONS DE BASE :")
    print("1. Addition")
    print("2. Soustraction") 
    print("3. Multiplication")
    print("4. Division")
    print("5. Puissance")
    
    print("\n📐 FONCTIONS TRIGONOMÉTRIQUES :")
    print("6. Sinus (radians)")
    print("7. Cosinus (radians)")
    print("8. Tangente (radians)")
    print("9. Sinus (degrés)")
    print("10. Cosinus (degrés)")
    print("11. Tangente (degrés)")
    
    print("\n🔄 FONCTIONS TRIGONOMÉTRIQUES INVERSES :")
    print("12. Arcsinus")
    print("13. Arccosinus")
    print("14. Arctangente")
    
    print("\n📈 FONCTIONS EXPONENTIELLES ET LOGARITHMIQUES :")
    print("15. Logarithme naturel (ln)")
    print("16. Logarithme base 10")
    print("17. Exponentielle (e^x)")
    
    print("\n√ FONCTIONS DE RACINES :")
    print("18. Racine carrée")
    print("19. Racine cubique")
    print("20. Racine n-ième")
    
    print("\n🧮 FONCTIONS DIVERSES :")
    print("21. Valeur absolue")
    print("22. Factorielle")
    print("23. Modulo")
    print("24. PGCD")
    print("25. Partie entière")
    print("26. Arrondi")
    
    print("\n🌐 CONSTANTES :")
    print("27. π (Pi)")
    print("28. e (Euler)")
    
    try:
        operation = input("\n🎯 Choisissez une opération (1-28) : ").strip()
        
        # Opérations de base (nécessitent deux valeurs)
        if operation in ['1', '2', '3', '4', '5']:
            valeur1 = float(input("Entrez le premier nombre : "))
            valeur2 = float(input("Entrez le deuxième nombre : "))
            
            if operation == '1':
                resultat = mathematique.addition(valeur1, valeur2)
                print(f"\n✅ Résultat : {valeur1} + {valeur2} = {resultat}")
            elif operation == '2':
                resultat = mathematique.soustraction(valeur1, valeur2)
                print(f"\n✅ Résultat : {valeur1} - {valeur2} = {resultat}")
            elif operation == '3':
                resultat = mathematique.multiplication(valeur1, valeur2)
                print(f"\n✅ Résultat : {valeur1} × {valeur2} = {resultat}")
            elif operation == '4':
                resultat = mathematique.division(valeur1, valeur2)
                if isinstance(resultat, str):
                    print(f"\n❌ {resultat}")
                else:
                    print(f"\n✅ Résultat : {valeur1} ÷ {valeur2} = {resultat}")
            elif operation == '5':
                resultat = mathematique.puissance(valeur1, valeur2)
                print(f"\n✅ Résultat : {valeur1}^{valeur2} = {resultat}")
                
        # Fonctions trigonométriques (une valeur)
        elif operation in ['6', '7', '8', '9', '10', '11']:
            valeur = float(input("Entrez l'angle : "))
            
            if operation == '6':
                resultat = mathematique.sinus(valeur)
                print(f"\n✅ Résultat : sin({valeur} rad) = {resultat}")
            elif operation == '7':
                resultat = mathematique.cosinus(valeur)
                print(f"\n✅ Résultat : cos({valeur} rad) = {resultat}")
            elif operation == '8':
                resultat = mathematique.tangente(valeur)
                if isinstance(resultat, str):
                    print(f"\n❌ {resultat}")
                else:
                    print(f"\n✅ Résultat : tan({valeur} rad) = {resultat}")
            elif operation == '9':
                resultat = mathematique.sinus_degres(valeur)
                print(f"\n✅ Résultat : sin({valeur}°) = {resultat}")
            elif operation == '10':
                resultat = mathematique.cosinus_degres(valeur)
                print(f"\n✅ Résultat : cos({valeur}°) = {resultat}")
            elif operation == '11':
                resultat = mathematique.tangente_degres(valeur)
                if isinstance(resultat, str):
                    print(f"\n❌ {resultat}")
                else:
                    print(f"\n✅ Résultat : tan({valeur}°) = {resultat}")
                    
        # Fonctions trigonométriques inverses
        elif operation in ['12', '13', '14']:
            valeur = float(input("Entrez la valeur : "))
            
            if operation == '12':
                resultat = mathematique.arcsinus(valeur)
                if isinstance(resultat, str):
                    print(f"\n❌ {resultat}")
                else:
                    print(f"\n✅ Résultat : arcsin({valeur}) = {resultat} rad = {mathematique.conversion_radians_vers_degres(resultat)}°")
            elif operation == '13':
                resultat = mathematique.arccosinus(valeur)
                if isinstance(resultat, str):
                    print(f"\n❌ {resultat}")
                else:
                    print(f"\n✅ Résultat : arccos({valeur}) = {resultat} rad = {mathematique.conversion_radians_vers_degres(resultat)}°")
            elif operation == '14':
                resultat = mathematique.arctangente(valeur)
                print(f"\n✅ Résultat : arctan({valeur}) = {resultat} rad = {mathematique.conversion_radians_vers_degres(resultat)}°")
                
        # Fonctions exponentielles et logarithmiques
        elif operation in ['15', '16', '17']:
            valeur = float(input("Entrez la valeur : "))
            
            if operation == '15':
                resultat = mathematique.logarithme_naturel(valeur)
                if isinstance(resultat, str):
                    print(f"\n❌ {resultat}")
                else:
                    print(f"\n✅ Résultat : ln({valeur}) = {resultat}")
            elif operation == '16':
                resultat = mathematique.logarithme_base10(valeur)
                if isinstance(resultat, str):
                    print(f"\n❌ {resultat}")
                else:
                    print(f"\n✅ Résultat : log₁₀({valeur}) = {resultat}")
            elif operation == '17':
                resultat = mathematique.exponentielle(valeur)
                if isinstance(resultat, str):
                    print(f"\n❌ {resultat}")
                else:
                    print(f"\n✅ Résultat : e^{valeur} = {resultat}")
                    
        # Fonctions de racines
        elif operation in ['18', '19', '20']:
            if operation == '20':
                valeur = float(input("Entrez la valeur : "))
                n = float(input("Entrez l'ordre de la racine : "))
                resultat = mathematique.racine_n(valeur, n)
                if isinstance(resultat, str):
                    print(f"\n❌ {resultat}")
                else:
                    print(f"\n✅ Résultat : ⁿ√{valeur} (n={n}) = {resultat}")
            else:
                valeur = float(input("Entrez la valeur : "))
                
                if operation == '18':
                    resultat = mathematique.racine_carree(valeur)
                    if isinstance(resultat, str):
                        print(f"\n❌ {resultat}")
                    else:
                        print(f"\n✅ Résultat : √{valeur} = {resultat}")
                elif operation == '19':
                    resultat = mathematique.racine_cubique(valeur)
                    print(f"\n✅ Résultat : ³√{valeur} = {resultat}")
                    
        # Fonctions diverses
        elif operation in ['21', '22', '23', '24', '25', '26']:
            if operation in ['23', '24']:  # Modulo et PGCD nécessitent deux valeurs
                valeur1 = float(input("Entrez le premier nombre : "))
                valeur2 = float(input("Entrez le deuxième nombre : "))
                
                if operation == '23':
                    resultat = mathematique.modulo(valeur1, valeur2)
                    if isinstance(resultat, str):
                        print(f"\n❌ {resultat}")
                    else:
                        print(f"\n✅ Résultat : {valeur1} mod {valeur2} = {resultat}")
                elif operation == '24':
                    resultat = mathematique.pgcd(valeur1, valeur2)
                    print(f"\n✅ Résultat : PGCD({int(valeur1)}, {int(valeur2)}) = {resultat}")
            elif operation == '26':  # Arrondi avec nombre de décimales
                valeur = float(input("Entrez la valeur : "))
                decimales = int(input("Entrez le nombre de décimales (par défaut 0) : ") or 0)
                resultat = mathematique.arrondi(valeur, decimales)
                print(f"\n✅ Résultat : arrondi({valeur}, {decimales}) = {resultat}")
            else:
                valeur = float(input("Entrez la valeur : "))
                
                if operation == '21':
                    resultat = mathematique.valeur_absolue(valeur)
                    print(f"\n✅ Résultat : |{valeur}| = {resultat}")
                elif operation == '22':
                    resultat = mathematique.factorielle(int(valeur))
                    if isinstance(resultat, str):
                        print(f"\n❌ {resultat}")
                    else:
                        print(f"\n✅ Résultat : {int(valeur)}! = {resultat}")
                elif operation == '25':
                    resultat = mathematique.partie_entiere(valeur)
                    print(f"\n✅ Résultat : floor({valeur}) = {resultat}")
                    
        # Constantes
        elif operation in ['27', '28']:
            if operation == '27':
                resultat = mathematique.pi()
                print(f"\n✅ π = {resultat}")
            elif operation == '28':
                resultat = mathematique.e()
                print(f"\n✅ e = {resultat}")
                
        else:
            print("\n❌ Opération non reconnue. Veuillez choisir un nombre entre 1 et 28.")
            
    except ValueError:
        print("\n❌ Erreur : Veuillez entrer des nombres valides.")
    except Exception as e:
        print(f"\n❌ Erreur inattendue : {e}")

def operation():
    """
    Fonction de compatibilité - appelle la version scientifique
    """
    operation_scientifique()