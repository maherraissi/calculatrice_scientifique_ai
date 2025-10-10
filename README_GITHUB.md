# 🔬 Calculatrice Scientifique Avancée

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Tests](https://img.shields.io/badge/Tests-29%2F29%20%E2%9C%85-brightgreen.svg)](tests/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Interface](https://img.shields.io/badge/Interface-GUI%20%2B%20Web-orange.svg)](#interfaces)

> **Calculatrice scientifique modulaire** développée en Python avec **30+ fonctions mathématiques** et **6 interfaces utilisateur modernes**.

![Calculatrice Scientifique](https://img.shields.io/badge/🔬-Calculatrice%20Scientifique-brightgreen?style=for-the-badge)

## ✨ **Fonctionnalités Principales**

### 🧮 **Fonctions Mathématiques (30+)**
- **📐 Trigonométriques** : sin, cos, tan (radians/degrés) + inverses
- **📈 Logarithmiques** : ln, log₁₀, log_base, e^x  
- **√ Racines** : √, ³√, ⁿ√
- **🔢 Diverses** : factorielle, absolue, modulo, PGCD
- **🌐 Constantes** : π, e
- **🔄 Conversions** : radians ↔ degrés

### 🖥️ **Interfaces Utilisateur (6)**
1. **🔬 Interface Graphique Scientifique** (tkinter)
2. **🌐 Interface Web Scientifique** (HTML/CSS/JS)
3. **📟 Interface Console Scientifique** (28 opérations)
4. **🧮 Interface Graphique Simple** (tkinter)
5. **🌐 Interface Web Simple** (HTML/CSS/JS)
6. **📱 Interface Console Simple** (5 opérations)

### 🧪 **Tests et Validation**
- **29 tests unitaires** avec pytest
- **Couverture complète** des fonctions
- **Validation automatisée** CI/CD ready

## 🚀 **Installation et Utilisation**

### **Prérequis**
```bash
Python 3.7+
pip install pytest  # Pour les tests
```

### **Installation**
```bash
# Cloner le repository
git clone https://github.com/raissimaher/calculatrice-scientifique-avancee.git
cd calculatrice-scientifique-avancee

# Installer les dépendances
pip install pytest
```

### **Utilisation Rapide**

#### **🎯 Menu Principal (Recommandé)**
```bash
python main_scientifique.py
```

#### **🔬 Interface Graphique Scientifique**
```bash
python calculatrice_scientifique_gui.py
```

#### **🌐 Interface Web Scientifique**
```bash
python serveur_scientifique.py
# Ouvre automatiquement http://localhost:8001/calculatrice_scientifique_web.html
```

## 📊 **Architecture du Projet**

```
calculatrice-scientifique-avancee/
├── 🧮 **MODULES PRINCIPAUX**
│   ├── mathematique.py              # 30+ fonctions scientifiques
│   ├── calculatrice.py              # Interface de base
│   ├── calculatrice_scientifique.py # Interface scientifique console
│   └── main.py / main_scientifique.py # Programmes principaux
│
├── 🖥️ **INTERFACES GRAPHIQUES**
│   ├── calculatrice_gui.py          # Interface tkinter simple
│   ├── calculatrice_scientifique_gui.py # Interface tkinter scientifique
│   ├── calculatrice_web.html        # Interface web simple
│   ├── calculatrice_scientifique_web.html # Interface web scientifique
│   ├── serveur_web.py              # Serveur web simple
│   └── serveur_scientifique.py     # Serveur web scientifique
│
├── 🧪 **TESTS**
│   ├── tests/
│   │   ├── test_normal.py           # Tests valeurs normales
│   │   ├── test_limites.py          # Tests cas limites
│   │   ├── test_erreurs.py          # Tests gestion erreurs
│   │   └── test_scientifique.py     # Tests fonctions scientifiques
│   └── pyproject.toml               # Configuration pytest
│
└── 📚 **DOCUMENTATION**
    ├── README.md                    # Ce fichier
    ├── README_SCIENTIFIQUE.md       # Documentation détaillée
    ├── GUIDE_NAVIGATEUR.md          # Guide interface web
    └── PROJET_FINAL_SCIENTIFIQUE.md # Documentation complète
```

## 🧪 **Tests**

```bash
# Tous les tests (29 tests)
python -m pytest tests/ -v

# Tests par catégorie
python -m pytest tests/test_scientifique.py -v    # Tests scientifiques
python -m pytest tests/test_normal.py -v          # Tests normaux
python -m pytest tests/test_limites.py -v         # Tests limites
python -m pytest tests/test_erreurs.py -v         # Tests erreurs
```

## 📸 **Démonstrations**

### **Interface Graphique Scientifique**
- Design moderne style calculatrice professionnelle
- Mode radians/degrés sélectionnable
- Boutons catégorisés par couleur
- Gestion d'erreurs avancée

### **Interface Web Responsive**
- Design web moderne avec dégradés
- Support clavier complet
- Aide intégrée
- Responsive (mobile/desktop)

## 🎯 **Exemples d'Utilisation**

```python
import mathematique

# Trigonométrie
print(f"sin(30°) = {mathematique.sinus_degres(30)}")      # 0.5
print(f"cos(60°) = {mathematique.cosinus_degres(60)}")    # 0.5

# Logarithmes
print(f"ln(e) = {mathematique.logarithme_naturel(mathematique.e())}")  # 1.0
print(f"log₁₀(100) = {mathematique.logarithme_base10(100)}")           # 2.0

# Racines et puissances
print(f"√16 = {mathematique.racine_carree(16)}")          # 4.0
print(f"5! = {mathematique.factorielle(5)}")              # 120

# Constantes
print(f"π = {mathematique.pi():.6f}")                     # 3.141593
```

## 🏗️ **Développement**

### **Structure Modulaire**
- **mathematique.py** : Fonctions mathématiques pures
- **calculatrice.py** : Logique d'interface utilisateur
- **Tests complets** : Validation de toutes les fonctions

### **Extensibilité**
- Architecture modulaire pour ajouts faciles
- Tests automatisés pour validation
- Documentation complète

## 🤝 **Contribution**

Les contributions sont les bienvenues ! 

1. Fork le projet
2. Créer une branche (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Commit (`git commit -am 'Ajouter nouvelle fonctionnalité'`)
4. Push (`git push origin feature/nouvelle-fonctionnalite`)
5. Ouvrir une Pull Request

## 📋 **Roadmap**

- [ ] Interface mobile native
- [ ] Graphiques et visualisations
- [ ] Historique des calculs
- [ ] Export des résultats
- [ ] Mode programmeur (binaire, hexadécimal)

## 📄 **Licence**

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 👨‍💻 **Auteur**

**Raissi Maher** - [@raissimaher](https://github.com/raissimaher)

- 🔬 Calculatrice scientifique avancée
- 🧪 29/29 tests validés
- 🎯 6 interfaces utilisateur
- 📚 Documentation complète

---

⭐ **N'hésitez pas à mettre une étoile si ce projet vous a été utile !**