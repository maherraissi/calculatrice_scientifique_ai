"""
Programme principal de la calculatrice modulaire

Ce programme utilise :
- Le module mathematique : pour les opérations de calcul
- Le module calculatrice : pour l'interface utilisateur et la logique principale

Exécution : python main.py
"""

import calculatrice

if __name__ == "__main__":
    print("Démarrage de la calculatrice modulaire...\n")
    
    # Boucle pour permettre plusieurs calculs
    while True:
        calculatrice.operation()
        
        continuer = input("\nVoulez-vous effectuer un autre calcul ? (oui/non) : ").lower().strip()
        if continuer not in ['oui', 'o', 'yes', 'y']:
            break
        print("\n" + "="*50 + "\n")
    
    print("\nMerci d'avoir utilisé la calculatrice modulaire !")