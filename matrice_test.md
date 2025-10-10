# Matrice de Test - Calculatrice Modulaire

## Dossier de Test - Matrice Bidirectionnelle

Cette matrice documente tous les cas de test pour valider les modules de la calculatrice.

| Test ID | Méthode | Valeur 1 | Valeur 2 | Opération | Résultat Attendu | Résultat Observé | Statut du Test |
|---------|---------|----------|----------|-----------|------------------|------------------|----------------|
| T1      | addition | 3 | 2 | 3 + 2 | 5 | 5 | Passé |
| T2      | addition | -1 | 1 | -1 + 1 | 0 | 0 | Passé |
| T3      | addition | 0 | 0 | 0 + 0 | 0 | 0 | Passé |
| T4      | soustraction | 3 | 2 | 3 - 2 | 1 | 1 | Passé |
| T5      | soustraction | 0 | 5 | 0 - 5 | -5 | -5 | Passé |
| T6      | soustraction | -3 | -2 | -3 - (-2) | -1 | -1 | Passé |
| T7      | multiplication | 3 | 2 | 3 * 2 | 6 | 6 | Passé |
| T8      | multiplication | -1 | 5 | -1 * 5 | -5 | -5 | Passé |
| T9      | multiplication | 0 | 100 | 0 * 100 | 0 | 0 | Passé |
| T10     | division | 6 | 2 | 6 / 2 | 3 | 3.0 | Passé |
| T11     | division | -10 | 2 | -10 / 2 | -5 | -5.0 | Passé |
| T12     | division | 1 | 1 | 1 / 1 | 1 | 1.0 | Passé |
| T13     | division | 10 | 0 | 10 / 0 | "Erreur : Division par zéro!" | "Erreur : Division par zéro!" | Passé |
| T14     | puissance | 2 | 3 | 2^3 | 8 | 8 | Passé |
| T15     | puissance | 5 | 0 | 5^0 | 1 | 1 | Passé |
| T16     | puissance | 10 | 1 | 10^1 | 10 | 10 | Passé |
| T17     | puissance | 0 | 1000 | 0^1000 | 0 | 0 | Passé |

## Instructions pour remplir la matrice

1. **Résultat Observé** : À remplir après l'exécution des tests unitaires avec pytest
2. **Statut du Test** : Marquer "Passé" si le résultat observé correspond au résultat attendu, "Échoué" sinon

## Catégories de tests

### Tests normaux (test_normal.py)
- T1, T4, T7, T10, T14 : Tests avec des valeurs standards

### Tests limites (test_limites.py)  
- T2, T3, T5, T6, T9, T12, T15, T16, T17 : Tests avec zéro et cas particuliers

### Tests erreurs (test_erreurs.py)
- T13 : Test de gestion d'erreur (division par zéro)

## Commandes pour exécuter les tests

```bash
# Installer pytest si nécessaire
pip install pytest

# Exécuter tous les tests
pytest tests/ -v

# Exécuter un fichier de test spécifique
pytest tests/test_normal.py -v
pytest tests/test_limites.py -v  
pytest tests/test_erreurs.py -v

# Exécuter un test spécifique
pytest tests/test_normal.py::TestOperationsNormales::test_addition_normale -v
```

## Critères de réussite

- **Passé** : Le résultat observé correspond exactement au résultat attendu
- **Échoué** : Le résultat observé diffère du résultat attendu

## Notes importantes

- La division par zéro doit retourner le message exact : "Erreur : Division par zéro!"
- Les résultats numériques doivent être précis (attention aux nombres flottants)
- Tous les tests doivent passer pour valider le module mathematique