"""
Interface graphique scientifique avancée pour la calculatrice
Utilise tkinter avec une disposition style calculatrice scientifique
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math
import mathematique
import os
import subprocess
import sys

class CalculatriceScientifiqueGUI:
    def creer_controles_mode(self, parent):
        """Créer les contrôles de mode (radians/degrés, historique, bouton caméra)"""
        controles_frame = tk.Frame(parent, bg='#1e1e1e')
        controles_frame.pack(fill='x', pady=5)

        # Mode angle
        tk.Label(controles_frame, text="Mode angle:", 
                font=("Arial", 10), bg='#1e1e1e', fg='#ffffff').pack(side='left', padx=5)

        rad_btn = tk.Radiobutton(controles_frame, text="Radians", variable=self.angle_mode,
                                value="radians", font=("Arial", 10),
                                bg='#1e1e1e', fg='#ffffff', selectcolor='#444444')
        rad_btn.pack(side='left', padx=5)

        deg_btn = tk.Radiobutton(controles_frame, text="Degrés", variable=self.angle_mode,
                                value="degres", font=("Arial", 10),
                                bg='#1e1e1e', fg='#ffffff', selectcolor='#444444')
        deg_btn.pack(side='left', padx=5)

        # Bouton historique/mémoire
        tk.Button(controles_frame, text="🗂️ Historique", 
                 command=self.afficher_historique,
                 font=("Arial", 9), bg='#444444', fg='#ffffff',
                 relief='raised', bd=2).pack(side='right', padx=5)

        # Bouton caméra doigts (déclenche la méthode d'ouverture de la caméra)
        tk.Button(controles_frame, text="📷 Caméra doigts", 
                 command=self.ouvrir_camera_doigts,
                 font=("Arial", 9), bg='#27ae60', fg='#ffffff',
                 relief='raised', bd=2).pack(side='right', padx=5)
    def __init__(self, root):
        self.root = root
        self.root.title("🔬 Calculatrice Scientifique Avancée")
        self.root.geometry("800x600")
        self.root.configure(bg='#1e1e1e')
        
        # Variables pour l'affichage et les calculs
        self.affichage = tk.StringVar(value="0")
        self.expression = ""
        self.angle_mode = tk.StringVar(value="radians")  # radians ou degrés
        
        self.creer_interface()
        
    def creer_interface(self):
        """Créer tous les éléments de l'interface scientifique"""
        # Titre
        titre = tk.Label(self.root, text="🔬 CALCULATRICE SCIENTIFIQUE", 
                        font=("Arial", 20, "bold"), bg='#1e1e1e', fg='#00ff88')
        titre.pack(pady=10)

        # Affichage principal
        self.label_affichage = tk.Label(self.root, textvariable=self.affichage,
                                       font=("Consolas", 24, "bold"),
                                       bg='#000000', fg='#00ff88',
                                       height=2, anchor='e', justify='right',
                                       padx=10)
        self.label_affichage.pack(fill='x', padx=5, pady=5)

        # Affichage de l'expression
        self.expression_label = tk.Label(self.root, text="",
                                        font=("Consolas", 12),
                                        bg='#1a1a1a', fg='#888888',
                                        height=1, anchor='e', justify='right',
                                        padx=10)
        self.expression_label.pack(fill='x', padx=5, pady=(0,5))

        # Frame principal
        main_frame = tk.Frame(self.root, bg='#1e1e1e')
        main_frame.pack(expand=True, fill='both', padx=10, pady=5)

        # Ajout des autres contrôles et boutons
        self.creer_controles_mode(main_frame)
        self.creer_boutons(main_frame)
        
    def creer_boutons(self, parent):
        """Créer tous les boutons de la calculatrice scientifique"""
        
        boutons_frame = tk.Frame(parent, bg='#1e1e1e')
        boutons_frame.pack(expand=True, fill='both')
        
        # Configuration des styles de boutons
        styles = {
            'nombre': {'bg': '#333333', 'fg': '#ffffff', 'font': ('Arial', 12, 'bold')},
            'operation': {'bg': '#ff6b35', 'fg': '#ffffff', 'font': ('Arial', 12, 'bold')},
            'fonction': {'bg': '#4a90e2', 'fg': '#ffffff', 'font': ('Arial', 10, 'bold')},
            'special': {'bg': '#e74c3c', 'fg': '#ffffff', 'font': ('Arial', 10, 'bold')},
            'constante': {'bg': '#9b59b6', 'fg': '#ffffff', 'font': ('Arial', 10, 'bold')}
        }
        
        # Définition des boutons par ligne
        boutons = [
            # Ligne 1: Fonctions spéciales
            [('C', 'special', self.effacer), ('CE', 'special', self.effacer_entree), ('⌫', 'special', self.supprimer), ('±', 'fonction', lambda: self.fonction_simple('neg'))],
            
            # Ligne 2: Fonctions trigonométriques
            [('sin', 'fonction', lambda: self.fonction_trigo('sin')), ('cos', 'fonction', lambda: self.fonction_trigo('cos')), ('tan', 'fonction', lambda: self.fonction_trigo('tan')), ('(', 'operation', lambda: self.ajouter_caractere('('))],
            
            # Ligne 3: Fonctions trigonométriques inverses  
            [('asin', 'fonction', lambda: self.fonction_trigo_inv('asin')), ('acos', 'fonction', lambda: self.fonction_trigo_inv('acos')), ('atan', 'fonction', lambda: self.fonction_trigo_inv('atan')), (')', 'operation', lambda: self.ajouter_caractere(')'))],
            
            # Ligne 4: Fonctions exponentielles et logarithmiques
            [('ln', 'fonction', lambda: self.fonction_simple('ln')), ('log', 'fonction', lambda: self.fonction_simple('log')), ('eˣ', 'fonction', lambda: self.fonction_simple('exp')), ('÷', 'operation', lambda: self.operation('/'))],
            
            # Ligne 5: Racines et puissances
            [('√', 'fonction', lambda: self.fonction_simple('sqrt')), ('∛', 'fonction', lambda: self.fonction_simple('cbrt')), ('x²', 'fonction', lambda: self.fonction_simple('square')), ('×', 'operation', lambda: self.operation('*'))],
            
            # Ligne 6: Nombres et opérations
            [('7', 'nombre', lambda: self.ajouter_nombre('7')), ('8', 'nombre', lambda: self.ajouter_nombre('8')), ('9', 'nombre', lambda: self.ajouter_nombre('9')), ('-', 'operation', lambda: self.operation('-'))],
            
            # Ligne 7
            [('4', 'nombre', lambda: self.ajouter_nombre('4')), ('5', 'nombre', lambda: self.ajouter_nombre('5')), ('6', 'nombre', lambda: self.ajouter_nombre('6')), ('+', 'operation', lambda: self.operation('+'))],
            
            # Ligne 8
            [('1', 'nombre', lambda: self.ajouter_nombre('1')), ('2', 'nombre', lambda: self.ajouter_nombre('2')), ('3', 'nombre', lambda: self.ajouter_nombre('3')), ('xʸ', 'fonction', lambda: self.operation('**'))],
            
            # Ligne 9
            [('0', 'nombre', lambda: self.ajouter_nombre('0')), ('.', 'nombre', lambda: self.ajouter_caractere('.')), ('π', 'constante', lambda: self.ajouter_constante('pi')), ('=', 'special', self.calculer)],
            
            # Ligne 10: Fonctions supplémentaires
            [('e', 'constante', lambda: self.ajouter_constante('e')), ('n!', 'fonction', lambda: self.fonction_simple('fact')), ('|x|', 'fonction', lambda: self.fonction_simple('abs')), ('mod', 'operation', lambda: self.operation('%'))]
        ]
        
        # Créer la grille de boutons
        for i, ligne in enumerate(boutons):
            for j, (texte, style, commande) in enumerate(ligne):
                btn = tk.Button(boutons_frame, text=texte, command=commande,
                               width=8, height=2, relief='raised', bd=2,
                               **styles[style])
                btn.grid(row=i, column=j, padx=2, pady=2, sticky='nsew')
        
        # Configuration de la grille pour qu'elle s'étende
        for i in range(len(boutons)):
            boutons_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            boutons_frame.grid_columnconfigure(j, weight=1)
            
    def ajouter_nombre(self, nombre):
        """Ajouter un chiffre à l'affichage"""
        if self.affichage.get() == "0" or self.affichage.get() == "Erreur":
            self.affichage.set(nombre)
        else:
            self.affichage.set(self.affichage.get() + nombre)
            
    def ajouter_caractere(self, char):
        """Ajouter un caractère spécial"""
        if self.affichage.get() == "0" or self.affichage.get() == "Erreur":
            if char != ')':
                self.affichage.set(char)
        else:
            self.affichage.set(self.affichage.get() + char)
            
    def ajouter_constante(self, constante):
        """Ajouter une constante mathématique"""
        if constante == 'pi':
            valeur = str(mathematique.pi())
        elif constante == 'e':
            valeur = str(mathematique.e())
        else:
            valeur = constante
            
        if self.affichage.get() == "0" or self.affichage.get() == "Erreur":
            self.affichage.set(valeur)
        else:
            self.affichage.set(self.affichage.get() + valeur)
            
    def operation(self, op):
        """Ajouter une opération"""
        current = self.affichage.get()
        if current != "Erreur":
            self.affichage.set(current + op)
            
    def fonction_simple(self, fonction):
        """Appliquer une fonction simple à la valeur actuelle"""
        try:
            valeur_str = self.affichage.get()
            valeur = float(valeur_str) if valeur_str != "Erreur" else 0
            
            if fonction == 'ln':
                resultat = mathematique.logarithme_naturel(valeur)
            elif fonction == 'log':
                resultat = mathematique.logarithme_base10(valeur)
            elif fonction == 'exp':
                resultat = mathematique.exponentielle(valeur)
            elif fonction == 'sqrt':
                resultat = mathematique.racine_carree(valeur)
            elif fonction == 'cbrt':
                resultat = mathematique.racine_cubique(valeur)
            elif fonction == 'square':
                resultat = mathematique.puissance(valeur, 2)
            elif fonction == 'fact':
                resultat = mathematique.factorielle(int(valeur))
            elif fonction == 'abs':
                resultat = mathematique.valeur_absolue(valeur)
            elif fonction == 'neg':
                resultat = -valeur
            else:
                resultat = "Erreur"
                
            if isinstance(resultat, str):
                self.affichage.set("Erreur")
                messagebox.showerror("Erreur", resultat)
            else:
                self.affichage.set(str(resultat))
                
        except Exception as e:
            self.affichage.set("Erreur")
            messagebox.showerror("Erreur", f"Erreur de calcul : {e}")
            
    def fonction_trigo(self, fonction):
        """Appliquer une fonction trigonométrique"""
        try:
            valeur_str = self.affichage.get()
            valeur = float(valeur_str) if valeur_str != "Erreur" else 0
            
            if self.angle_mode.get() == "degres":
                if fonction == 'sin':
                    resultat = mathematique.sinus_degres(valeur)
                elif fonction == 'cos':
                    resultat = mathematique.cosinus_degres(valeur)
                elif fonction == 'tan':
                    resultat = mathematique.tangente_degres(valeur)
            else:  # radians
                if fonction == 'sin':
                    resultat = mathematique.sinus(valeur)
                elif fonction == 'cos':
                    resultat = mathematique.cosinus(valeur)
                elif fonction == 'tan':
                    resultat = mathematique.tangente(valeur)
                    
            if isinstance(resultat, str):
                self.affichage.set("Erreur")
                messagebox.showerror("Erreur", resultat)
            else:
                self.affichage.set(str(resultat))
                
        except Exception as e:
            self.affichage.set("Erreur")
            messagebox.showerror("Erreur", f"Erreur de calcul : {e}")
            
    def fonction_trigo_inv(self, fonction):
        """Appliquer une fonction trigonométrique inverse"""
        try:
            valeur_str = self.affichage.get()
            valeur = float(valeur_str) if valeur_str != "Erreur" else 0
            
            if fonction == 'asin':
                resultat = mathematique.arcsinus(valeur)
            elif fonction == 'acos':
                resultat = mathematique.arccosinus(valeur)
            elif fonction == 'atan':
                resultat = mathematique.arctangente(valeur)
                
            if isinstance(resultat, str):
                self.affichage.set("Erreur")
                messagebox.showerror("Erreur", resultat)
            else:
                # Convertir en degrés si mode degrés
                if self.angle_mode.get() == "degres" and not isinstance(resultat, str):
                    resultat = mathematique.conversion_radians_vers_degres(resultat)
                self.affichage.set(str(resultat))
                
        except Exception as e:
            self.affichage.set("Erreur")
            messagebox.showerror("Erreur", f"Erreur de calcul : {e}")
            
    def calculer(self):
        """Calculer l'expression complète"""
        try:
            expression = self.affichage.get()
            if expression == "Erreur":
                return
                
            # Remplacer les symboles spéciaux
            expression = expression.replace('×', '*').replace('÷', '/')
            
            # Évaluer l'expression
            resultat = eval(expression)
            self.affichage.set(str(resultat))
            
            # Ajouter à l'historique
            self.expression_label.config(text=f"= {resultat}")
            
        except Exception as e:
            self.affichage.set("Erreur")
            messagebox.showerror("Erreur", f"Erreur de calcul : {e}")
            
    def effacer(self):
        """Effacer complètement"""
        self.affichage.set("0")
        self.expression_label.config(text="")
        
    def effacer_entree(self):
        """Effacer la dernière entrée"""
        self.affichage.set("0")
        
    def supprimer(self):
        """Supprimer le dernier caractère"""
        current = self.affichage.get()
        if len(current) > 1:
            self.affichage.set(current[:-1])
        else:
            self.affichage.set("0")
            
    def afficher_historique(self):
        """Afficher l'historique des calculs"""
        messagebox.showinfo("Historique", 
                          "📋 Fonctionnalité historique\n\n" +
                          "🔬 Calculatrice scientifique avancée\n" +
                          "✅ Fonctions trigonométriques\n" +
                          "✅ Fonctions logarithmiques\n" +
                          "✅ Racines et puissances\n" +
                          "✅ Constantes mathématiques")

    def ouvrir_camera_doigts(self):
        """Lance la version de détection automatique des doigts en tant que processus séparé"""
        script = os.path.join(os.path.dirname(__file__), 'calculatrice_detection_auto.py')
        if not os.path.exists(script):
            messagebox.showerror('Erreur', f'Script de détection non trouvé: {script}')
            return
        try:
            if os.name == 'nt':
                subprocess.Popen([sys.executable, script], cwd=os.path.dirname(__file__), creationflags=subprocess.CREATE_NEW_CONSOLE)
            else:
                subprocess.Popen([sys.executable, script], cwd=os.path.dirname(__file__))
        except Exception as e:
            messagebox.showerror('Erreur', f'Impossible de lancer la détection des doigts:\n{e}')

def main():
    """Fonction principale pour lancer l'interface scientifique"""
    root = tk.Tk()
    app = CalculatriceScientifiqueGUI(root)
    
    # Centrer la fenêtre
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (800 // 2)
    y = (root.winfo_screenheight() // 2) - (600 // 2)
    root.geometry(f"800x600+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()