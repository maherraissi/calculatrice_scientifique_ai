"""
Programme principal pour la calculatrice scientifique
Permet de choisir entre les différentes interfaces disponibles
"""

import calculatrice_scientifique

def afficher_menu_principal():
    """Affiche le menu principal avec toutes les options disponibles"""
    
    print("🔬" + "="*60 + "🔬")
    print("    CALCULATRICE SCIENTIFIQUE AVANCÉE - MENU PRINCIPAL")
    print("🔬" + "="*60 + "🔬")
    
    print("\n🖥️  INTERFACES GRAPHIQUES DISPONIBLES :")
    print("1. 🔬 Interface Graphique Scientifique (tkinter)")
    print("2. 🌐 Interface Web Scientifique (navigateur)")
    print("3. 🧮 Interface Graphique Simple (tkinter)")
    print("4. 🌐 Interface Web Simple (navigateur)")
    
    print("\n📟 INTERFACES CONSOLE :")
    print("5. 🔬 Console Scientifique (28 fonctions)")
    print("6. 📱 Console Simple (5 opérations de base)")
    
    print("\n🧪 TESTS ET VALIDATION :")
    print("7. 🧪 Exécuter tous les tests")
    print("8. 🔬 Tests scientifiques uniquement")
    print("9. 📊 Tests de base uniquement")
    
    print("\n📚 DOCUMENTATION :")
    print("10. 📖 Afficher guide des fonctions scientifiques")
    print("11. 🎯 Exemples d'utilisation")
    
    print("\n0. ❌ Quitter")
    print("\n" + "="*62)

def afficher_guide_fonctions():
    """Affiche le guide des fonctions scientifiques"""
    
    print("\n🔬" + "="*50 + "🔬")
    print("         GUIDE DES FONCTIONS SCIENTIFIQUES")
    print("🔬" + "="*50 + "🔬")
    
    print("\n📐 TRIGONOMÉTRIQUES :")
    print("   sin, cos, tan (radians/degrés)")
    print("   asin, acos, atan (inverses)")
    
    print("\n📈 LOGARITHMIQUES :")
    print("   ln(x), log₁₀(x), log_base(x,b)")
    print("   e^x (exponentielle)")
    
    print("\n√ RACINES :")
    print("   √x (carrée), ³√x (cubique), ⁿ√x")
    
    print("\n🔢 DIVERSES :")
    print("   |x| (absolue), n! (factorielle)")
    print("   mod, pgcd, arrondi, partie entière")
    
    print("\n🌐 CONSTANTES :")
    print("   π (pi), e (Euler)")
    
    print("\n🔄 CONVERSIONS :")
    print("   radians ↔ degrés")

def afficher_exemples():
    """Affiche des exemples d'utilisation"""
    
    print("\n🎯" + "="*50 + "🎯")
    print("            EXEMPLES D'UTILISATION")
    print("🎯" + "="*50 + "🎯")
    
    import mathematique
    
    print("\n📐 TRIGONOMÉTRIE :")
    print(f"   sin(30°) = {mathematique.sinus_degres(30):.4f}")
    print(f"   cos(60°) = {mathematique.cosinus_degres(60):.4f}")
    print(f"   tan(45°) = {mathematique.tangente_degres(45):.4f}")
    
    print("\n📈 LOGARITHMES :")
    print(f"   ln(e) = {mathematique.logarithme_naturel(mathematique.e()):.4f}")
    print(f"   log₁₀(100) = {mathematique.logarithme_base10(100):.4f}")
    print(f"   log₂(8) = {mathematique.logarithme_base(8, 2):.4f}")
    
    print("\n√ RACINES :")
    print(f"   √16 = {mathematique.racine_carree(16):.4f}")
    print(f"   ³√27 = {mathematique.racine_cubique(27):.4f}")
    print(f"   ⁵√32 = {mathematique.racine_n(32, 5):.4f}")
    
    print("\n🔢 DIVERSES :")
    print(f"   5! = {mathematique.factorielle(5)}")
    print(f"   |−7| = {mathematique.valeur_absolue(-7)}")
    print(f"   17 mod 5 = {mathematique.modulo(17, 5)}")
    
    print("\n🌐 CONSTANTES :")
    print(f"   π = {mathematique.pi():.6f}")
    print(f"   e = {mathematique.e():.6f}")

def executer_choix(choix):
    """Exécute l'action correspondant au choix de l'utilisateur"""
    
    if choix == '1':
        print("\n🔬 Lancement de l'interface graphique scientifique...")
        try:
            import subprocess
            subprocess.run(['python', 'calculatrice_scientifique_gui.py'])
        except Exception as e:
            print(f"❌ Erreur : {e}")
            
    elif choix == '2':
        print("\n🌐 Lancement du serveur web scientifique...")
        try:
            import subprocess
            subprocess.run(['python', 'serveur_scientifique.py'])
        except Exception as e:
            print(f"❌ Erreur : {e}")
            
    elif choix == '3':
        print("\n🧮 Lancement de l'interface graphique simple...")
        try:
            import subprocess
            subprocess.run(['python', 'calculatrice_gui.py'])
        except Exception as e:
            print(f"❌ Erreur : {e}")
            
    elif choix == '4':
        print("\n🌐 Lancement du serveur web simple...")
        try:
            import subprocess
            subprocess.run(['python', 'serveur_web.py'])
        except Exception as e:
            print(f"❌ Erreur : {e}")
            
    elif choix == '5':
        print("\n🔬 Interface console scientifique :")
        calculatrice_scientifique.operation_scientifique()
        
    elif choix == '6':
        print("\n📱 Interface console simple :")
        import calculatrice
        calculatrice.operation()
        
    elif choix == '7':
        print("\n🧪 Exécution de tous les tests...")
        try:
            import subprocess
            subprocess.run(['python', '-m', 'pytest', 'tests/', '-v'])
        except Exception as e:
            print(f"❌ Erreur : {e}")
            
    elif choix == '8':
        print("\n🔬 Tests scientifiques uniquement...")
        try:
            import subprocess
            subprocess.run(['python', '-m', 'pytest', 'tests/test_scientifique.py', '-v'])
        except Exception as e:
            print(f"❌ Erreur : {e}")
            
    elif choix == '9':
        print("\n📊 Tests de base uniquement...")
        try:
            import subprocess
            subprocess.run(['python', '-m', 'pytest', 'tests/test_normal.py', 'tests/test_limites.py', 'tests/test_erreurs.py', '-v'])
        except Exception as e:
            print(f"❌ Erreur : {e}")
            
    elif choix == '10':
        afficher_guide_fonctions()
        
    elif choix == '11':
        afficher_exemples()
        
    elif choix == '0':
        return False
        
    else:
        print("\n❌ Choix invalide. Veuillez sélectionner une option entre 0 et 11.")
    
    return True

def main():
    """Fonction principale du menu"""
    
    print("🚀 Bienvenue dans la Calculatrice Scientifique Avancée !")
    
    while True:
        afficher_menu_principal()
        
        try:
            choix = input("\n🎯 Votre choix (0-11) : ").strip()
            
            if not executer_choix(choix):
                break
                
            if choix in ['1', '2', '3', '4', '7', '8', '9']:
                # Pour les actions qui lancent des processus externes
                pass
            else:
                # Pour les actions locales, demander si continuer
                continuer = input("\n📱 Appuyez sur Entrée pour revenir au menu (ou 'q' pour quitter) : ").strip().lower()
                if continuer == 'q':
                    break
                    
        except KeyboardInterrupt:
            print("\n\n👋 Au revoir !")
            break
        except Exception as e:
            print(f"\n❌ Erreur inattendue : {e}")
    
    print("\n🎉 Merci d'avoir utilisé la Calculatrice Scientifique Avancée !")
    print("📚 Documentation complète disponible dans README_SCIENTIFIQUE.md")

if __name__ == "__main__":
    main()