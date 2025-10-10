"""
Interface graphique pour la calculatrice modulaire
Utilise tkinter pour créer une interface utilisateur simple et intuitive
"""

import tkinter as tk
from tkinter import ttk, messagebox
import mathematique

class CalculatriceGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculatrice Modulaire - TP1")
        self.root.geometry("400x500")
        self.root.configure(bg='#f0f0f0')
        
        # Variables pour stocker les valeurs
        self.valeur1 = tk.StringVar()
        self.valeur2 = tk.StringVar()
        self.operation = tk.StringVar(value="addition")
        self.resultat = tk.StringVar(value="Résultat s'affichera ici")
        
        self.creer_interface()
        
    def creer_interface(self):
        """Créer tous les éléments de l'interface"""
        
        # Titre principal
        titre = tk.Label(self.root, text="🧮 Calculatrice Modulaire", 
                        font=("Arial", 18, "bold"), bg='#f0f0f0', fg='#2c3e50')
        titre.pack(pady=20)
        
        # Frame principale
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(expand=True, fill='both', padx=20, pady=10)
        
        # Section des entrées
        self.creer_section_entrees(main_frame)
        
        # Section des opérations
        self.creer_section_operations(main_frame)
        
        # Bouton de calcul
        self.creer_bouton_calcul(main_frame)
        
        # Section résultat
        self.creer_section_resultat(main_frame)
        
        # Boutons d'action
        self.creer_boutons_action(main_frame)
        
    def creer_section_entrees(self, parent):
        """Créer la section des entrées numériques"""
        
        # Frame pour les entrées
        entrees_frame = tk.LabelFrame(parent, text="📊 Valeurs", 
                                     font=("Arial", 12, "bold"),
                                     bg='#f0f0f0', fg='#34495e')
        entrees_frame.pack(fill='x', pady=10)
        
        # Premier nombre
        tk.Label(entrees_frame, text="Premier nombre :", 
                font=("Arial", 10), bg='#f0f0f0').grid(row=0, column=0, sticky='w', padx=10, pady=5)
        
        entry1 = tk.Entry(entrees_frame, textvariable=self.valeur1, 
                         font=("Arial", 12), width=15, justify='center')
        entry1.grid(row=0, column=1, padx=10, pady=5)
        
        # Deuxième nombre
        tk.Label(entrees_frame, text="Deuxième nombre :", 
                font=("Arial", 10), bg='#f0f0f0').grid(row=1, column=0, sticky='w', padx=10, pady=5)
        
        entry2 = tk.Entry(entrees_frame, textvariable=self.valeur2, 
                         font=("Arial", 12), width=15, justify='center')
        entry2.grid(row=1, column=1, padx=10, pady=5)
        
    def creer_section_operations(self, parent):
        """Créer la section de sélection d'opération"""
        
        # Frame pour les opérations
        ops_frame = tk.LabelFrame(parent, text="⚙️ Opération", 
                                 font=("Arial", 12, "bold"),
                                 bg='#f0f0f0', fg='#34495e')
        ops_frame.pack(fill='x', pady=10)
        
        # Options d'opérations avec émojis
        operations = [
            ("➕ Addition", "addition"),
            ("➖ Soustraction", "soustraction"),
            ("✖️ Multiplication", "multiplication"),
            ("➗ Division", "division"),
            ("🔢 Puissance", "puissance")
        ]
        
        # Créer les boutons radio
        for i, (texte, valeur) in enumerate(operations):
            rb = tk.Radiobutton(ops_frame, text=texte, variable=self.operation, 
                               value=valeur, font=("Arial", 10), bg='#f0f0f0',
                               activebackground='#e8f4fd')
            rb.grid(row=i//3, column=i%3, sticky='w', padx=15, pady=3)
            
    def creer_bouton_calcul(self, parent):
        """Créer le bouton de calcul principal"""
        
        bouton_calcul = tk.Button(parent, text="🚀 CALCULER", 
                                 command=self.calculer,
                                 font=("Arial", 14, "bold"),
                                 bg='#3498db', fg='white',
                                 height=2, width=20,
                                 relief='raised', bd=3,
                                 activebackground='#2980b9')
        bouton_calcul.pack(pady=20)
        
    def creer_section_resultat(self, parent):
        """Créer la section d'affichage du résultat"""
        
        # Frame pour le résultat
        resultat_frame = tk.LabelFrame(parent, text="📋 Résultat", 
                                      font=("Arial", 12, "bold"),
                                      bg='#f0f0f0', fg='#34495e')
        resultat_frame.pack(fill='x', pady=10)
        
        # Label pour afficher le résultat
        self.label_resultat = tk.Label(resultat_frame, textvariable=self.resultat,
                                      font=("Arial", 14, "bold"),
                                      bg='#f8f9fa', fg='#2c3e50',
                                      relief='sunken', bd=2,
                                      height=3, wraplength=350)
        self.label_resultat.pack(fill='x', padx=10, pady=10)
        
    def creer_boutons_action(self, parent):
        """Créer les boutons d'action (effacer, quitter, tests)"""
        
        # Frame pour les boutons
        boutons_frame = tk.Frame(parent, bg='#f0f0f0')
        boutons_frame.pack(fill='x', pady=10)
        
        # Bouton effacer
        btn_effacer = tk.Button(boutons_frame, text="🗑️ Effacer", 
                               command=self.effacer,
                               font=("Arial", 10),
                               bg='#e74c3c', fg='white',
                               width=12)
        btn_effacer.pack(side='left', padx=5)
        
        # Bouton tests
        btn_tests = tk.Button(boutons_frame, text="🧪 Tests", 
                             command=self.executer_tests,
                             font=("Arial", 10),
                             bg='#f39c12', fg='white',
                             width=12)
        btn_tests.pack(side='left', padx=5)
        
        # Bouton quitter
        btn_quitter = tk.Button(boutons_frame, text="❌ Quitter", 
                               command=self.root.quit,
                               font=("Arial", 10),
                               bg='#95a5a6', fg='white',
                               width=12)
        btn_quitter.pack(side='right', padx=5)
        
    def calculer(self):
        """Effectuer le calcul selon l'opération sélectionnée"""
        
        try:
            # Récupérer et valider les valeurs
            val1 = float(self.valeur1.get())
            val2 = float(self.valeur2.get())
            op = self.operation.get()
            
            # Effectuer le calcul selon l'opération
            if op == "addition":
                resultat = mathematique.addition(val1, val2)
                operation_str = f"{val1} + {val2}"
                
            elif op == "soustraction":
                resultat = mathematique.soustraction(val1, val2)
                operation_str = f"{val1} - {val2}"
                
            elif op == "multiplication":
                resultat = mathematique.multiplication(val1, val2)
                operation_str = f"{val1} × {val2}"
                
            elif op == "division":
                resultat = mathematique.division(val1, val2)
                operation_str = f"{val1} ÷ {val2}"
                
            elif op == "puissance":
                resultat = mathematique.puissance(val1, val2)
                operation_str = f"{val1} ^ {val2}"
                
            # Afficher le résultat
            if isinstance(resultat, str):  # Cas d'erreur (division par zéro)
                self.resultat.set(f"❌ {resultat}")
                self.label_resultat.configure(bg='#ffebee', fg='#c62828')
            else:
                self.resultat.set(f"✅ {operation_str} = {resultat}")
                self.label_resultat.configure(bg='#e8f5e8', fg='#2e7d32')
                
        except ValueError:
            messagebox.showerror("Erreur", "⚠️ Veuillez entrer des nombres valides !")
            self.resultat.set("❌ Erreur : Nombres invalides")
            self.label_resultat.configure(bg='#ffebee', fg='#c62828')
            
        except Exception as e:
            messagebox.showerror("Erreur", f"⚠️ Erreur inattendue : {e}")
            self.resultat.set(f"❌ Erreur : {e}")
            self.label_resultat.configure(bg='#ffebee', fg='#c62828')
            
    def effacer(self):
        """Effacer tous les champs"""
        self.valeur1.set("")
        self.valeur2.set("")
        self.operation.set("addition")
        self.resultat.set("Résultat s'affichera ici")
        self.label_resultat.configure(bg='#f8f9fa', fg='#2c3e50')
        
    def executer_tests(self):
        """Exécuter quelques tests de démonstration"""
        
        tests = [
            (3, 2, "addition", 5),
            (10, 3, "division", 3.3333333333333335),
            (2, 3, "puissance", 8),
            (10, 0, "division", "Erreur : Division par zéro!")
        ]
        
        resultats = []
        for val1, val2, op, attendu in tests:
            if op == "addition":
                resultat = mathematique.addition(val1, val2)
            elif op == "division":
                resultat = mathematique.division(val1, val2)
            elif op == "puissance":
                resultat = mathematique.puissance(val1, val2)
                
            statut = "✅ PASSÉ" if resultat == attendu else "❌ ÉCHOUÉ"
            resultats.append(f"{val1} {op} {val2} = {resultat} {statut}")
            
        message = "🧪 Résultats des tests :\n\n" + "\n".join(resultats)
        messagebox.showinfo("Tests de validation", message)

def main():
    """Fonction principale pour lancer l'interface graphique"""
    root = tk.Tk()
    app = CalculatriceGUI(root)
    
    # Centrer la fenêtre
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (400 // 2)
    y = (root.winfo_screenheight() // 2) - (500 // 2)
    root.geometry(f"400x500+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()