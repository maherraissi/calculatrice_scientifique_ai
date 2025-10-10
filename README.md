# Calculatrice Modulaire - TP1

## Description

Ce projet implémente une calculatrice modulaire en Python selon les spécifications du TP1. Le projet est organisé en deux modules distincts avec une suite complète de tests unitaires.

## Structure du projet

```
tp1/
├── mathematique.py          # Module contenant les 5 opérations mathématiques
├── calculatrice.py          # Module principal avec la fonction operation()
├── main.py                  # Programme principal
├── matrice_test.md          # Documentation de la matrice de test
├── pyproject.toml           # Configuration pytest
├── tests/                   # Dossier des tests unitaires
│   ├── __init__.py
│   ├── test_normal.py       # Tests avec valeurs normales
│   ├── test_limites.py      # Tests avec valeurs limites
│   └── test_erreurs.py      # Tests d'erreurs et cas exceptionnels
└── README.md                # Ce fichier
```

## Modules

### 1. Module mathematique.py

Contient 5 fonctions pour les opérations de base :

- `addition(a, b)` : Addition de deux nombres
- `soustraction(a, b)` : Soustraction de deux nombres  
- `multiplication(a, b)` : Multiplication de deux nombres
- `division(a, b)` : Division de deux nombres (gère la division par zéro)
- `puissance(a, b)` : Puissance (a^b)

### 2. Module calculatrice.py

Contient la fonction principale :

- `operation()` : Lit les entrées utilisateur et appelle les fonctions appropriées du module mathematique

### 3. Programme principal (main.py)

Orchestre l'exécution de la calculatrice en appelant la fonction `operation()` du module calculatrice.

## Utilisation

### Exécution de la calculatrice

```bash
python main.py
```

La calculatrice vous demandera :
1. Le premier nombre (valeur1)
2. Le deuxième nombre (valeur2)  
3. Le type d'opération (addition/soustraction/multiplication/division/puissance)

### Exemple d'utilisation

```
=== Calculatrice Modulaire ===
Options disponibles :
1. Addition
2. Soustraction
3. Multiplication
4. Division
5. Puissance

Entrez le premier nombre : 10
Entrez le deuxième nombre : 3

Choisissez l'opération :
Entrez votre choix (addition/soustraction/multiplication/division/puissance) : division

Résultat : 10.0 / 3.0 = 3.3333333333333335
```

## Tests unitaires

### Installation de pytest

```bash
pip install pytest
```

### Exécution des tests

```bash
# Tous les tests
pytest tests/ -v

# Tests par catégorie
pytest tests/test_normal.py -v      # Tests normaux
pytest tests/test_limites.py -v     # Tests limites  
pytest tests/test_erreurs.py -v     # Tests d'erreurs

# Test spécifique
pytest tests/test_normal.py::TestOperationsNormales::test_addition_normale -v
```

### Catégories de tests

1. **Tests normaux** (`test_normal.py`) : Valeurs standards
2. **Tests limites** (`test_limites.py`) : Cas particuliers avec zéro
3. **Tests erreurs** (`test_erreurs.py`) : Gestion d'erreurs comme division par zéro

### Matrice de test

La matrice de test complète est documentée dans `matrice_test.md` avec 17 cas de test couvrant :

- Tests T1-T17 selon les spécifications du TP
- Résultats attendus vs observés
- Statut de validation (Passé/Échoué)

## Validation

✅ **Tous les tests passent** (19/19 tests réussis)

Les modules respectent entièrement les spécifications :

- ✅ Module mathematique avec 5 fonctions distinctes
- ✅ Module calculatrice avec fonction operation()
- ✅ Programme principal utilisant uniquement operation()
- ✅ Gestion correcte de la division par zéro
- ✅ Tests unitaires complets avec pytest
- ✅ Matrice de test documentée

## Fonctionnalités avancées

- Gestion des nombres négatifs et décimaux
- Validation des entrées utilisateur
- Messages d'erreur clairs
- Interface utilisateur conviviale
- Documentation complète des tests
- Configuration pytest optimisée

## Auteur

Projet réalisé dans le cadre du TP1 - Développement d'une calculatrice modulaire avec tests unitaires.