# 🌐 GUIDE RAPIDE - Lancer la Calculatrice dans le Navigateur

## 🚀 **Méthode la Plus Simple**

### **1. Ouvrir un terminal dans le dossier du projet**
```bash
cd "d:\Cours2\Qauliter&test\tp1"
```

### **2. Lancer le serveur scientifique**
```bash
python serveur_scientifique.py
```

### **3. C'est tout ! 🎉**
- ✅ Le serveur démarre automatiquement
- ✅ Le navigateur s'ouvre automatiquement
- ✅ La calculatrice scientifique est prête à utiliser

---

## 🔗 **Liens Directs (après démarrage du serveur)**

| Interface | URL | Description |
|-----------|-----|-------------|
| **🔬 Scientifique** | `http://localhost:8001/calculatrice_scientifique_web.html` | **Interface complète avec 30+ fonctions** |
| **🧮 Simple** | `http://localhost:8001/calculatrice_web.html` | Interface basique (5 opérations) |

---

## 📱 **Alternatives de Lancement**

### **Option A : Menu Interactif**
```bash
python main_scientifique.py
```
**Puis choisir :**
- **Option 2** pour l'interface scientifique
- **Option 4** pour l'interface simple

### **Option B : Serveur Simple (Interface de Base)**
```bash
python serveur_web.py
```
**Accès :** `http://localhost:8000/calculatrice_web.html`

---

## 🔧 **Fonctionnalités de l'Interface Web Scientifique**

### **🖱️ Utilisation**
- **Clic** sur les boutons pour saisir
- **Clavier** support complet :
  - Chiffres : `0-9`
  - Opérations : `+`, `-`, `*`, `/`
  - Fonctions : `Enter` pour calculer, `Esc` pour effacer
  
### **📐 Mode Angle**
- **Radians** : pour calculs mathématiques précis
- **Degrés** : pour utilisation intuitive (30°, 45°, 90°)

### **🔬 Fonctions Disponibles**
- **Trigonométriques** : sin, cos, tan + inverses
- **Logarithmiques** : ln, log, e^x
- **Racines** : √, ³√, x^y
- **Diverses** : |x|, n!, mod
- **Constantes** : π, e

### **❓ Aide Intégrée**
- Clic sur le bouton **"❓ Aide"** pour le guide complet

---

## ⚡ **Test Rapide**

### **Essayez ces calculs :**
1. **Simple :** `10 + 5 =` → `15`
2. **Scientifique :** `sin(30°)` → `0.5` (en mode degrés)
3. **Logarithme :** `ln(e)` → `1`
4. **Racine :** `√16` → `4`
5. **Factorielle :** `5!` → `120`

---

## 🛑 **Arrêter le Serveur**

Dans le terminal où le serveur tourne :
```bash
Ctrl + C
```

---

## 🎯 **Résumé Ultra-Rapide**

```bash
# 1. Aller dans le dossier
cd "d:\Cours2\Qauliter&test\tp1"

# 2. Lancer le serveur scientifique
python serveur_scientifique.py

# 3. Utiliser ! (s'ouvre automatiquement dans le navigateur)
```

**🎉 C'est tout ! Votre calculatrice scientifique est maintenant accessible dans votre navigateur web !**