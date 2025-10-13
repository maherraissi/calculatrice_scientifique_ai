import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
import webbrowser

# Utiliser des chemins absolus pour éviter les problèmes avec les caractères spéciaux
ROOT = os.path.dirname(os.path.abspath(__file__))
def get_script_path(script_name):
    return os.path.normpath(os.path.join(ROOT, script_name))

SIMPLE_SCRIPT = get_script_path('calculatrice.py')
SCIENTIFIC_SCRIPT = get_script_path('calculatrice_scientifique_gui.py')
DETECTION_SCRIPT = get_script_path('calculatrice_detection_auto.py')
SERVEUR_WEB = get_script_path('serveur_web.py')
SERVEUR_SCI = get_script_path('serveur_scientifique.py')
# Absolute path to the current Python interpreter (helps when paths have spaces or special chars)
PYTHON_EXE = os.path.abspath(sys.executable)

class Launcher(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Lanceur Calculatrices')
        self.geometry('400x260')
        self.configure(bg='#1e1e1e')

        tk.Label(self, text='Choisissez une version à ouvrir', bg='#1e1e1e', fg='white', font=('Arial', 15, 'bold')).pack(pady=12)

        frame = tk.Frame(self, bg='#1e1e1e')
        frame.pack(pady=8)

        tk.Button(frame, text='Calculatrice Simple (Console)', width=28, command=self.launch_simple).pack(pady=6)
        tk.Button(frame, text='Calculatrice Scientifique (GUI)', width=28, command=self.launch_scientific).pack(pady=6)
        tk.Button(frame, text='Calculatrice Scientifique (Détection doigts)', width=28, command=self.launch_detection).pack(pady=6)
        tk.Button(frame, text='Calculatrice Web (navigateur)', width=28, command=self.launch_web).pack(pady=6)
        tk.Button(frame, text='Calculatrice Scientifique Web', width=28, command=self.launch_web_scientifique).pack(pady=6)

    def launch_simple(self):
        if not os.path.exists(SIMPLE_SCRIPT):
            messagebox.showerror('Erreur', f'Script non trouvé: {SIMPLE_SCRIPT}')
            return
        try:
            if os.name == 'nt':
                # Ouvre le script simple dans une nouvelle console sous Windows
                subprocess.Popen([PYTHON_EXE, SIMPLE_SCRIPT], cwd=ROOT, creationflags=subprocess.CREATE_NEW_CONSOLE)
            else:
                subprocess.Popen([PYTHON_EXE, SIMPLE_SCRIPT], cwd=ROOT)
        except Exception as e:
            messagebox.showerror('Erreur', f'Impossible de lancer la calculatrice simple:\n{e}')

    def launch_scientific(self):
        if not os.path.exists(SCIENTIFIC_SCRIPT):
            messagebox.showerror('Erreur', f'Script non trouvé: {SCIENTIFIC_SCRIPT}')
            return
        try:
            subprocess.Popen([PYTHON_EXE, SCIENTIFIC_SCRIPT], cwd=ROOT)
        except Exception as e:
            messagebox.showerror('Erreur', f'Impossible de lancer la calculatrice scientifique:\n{e}')

    def launch_detection(self):
        if not os.path.exists(DETECTION_SCRIPT):
            messagebox.showerror('Erreur', f'Script non trouvé: {DETECTION_SCRIPT}')
            return
        try:
            subprocess.Popen([PYTHON_EXE, DETECTION_SCRIPT], cwd=ROOT)
        except Exception as e:
            messagebox.showerror('Erreur', f'Impossible de lancer la version détection doigts:\n{e}')

    def launch_web(self):
        if not os.path.exists(SERVEUR_WEB):
            messagebox.showerror('Erreur', f'Serveur non trouvé: {SERVEUR_WEB}')
            return
        try:
            subprocess.Popen([PYTHON_EXE, SERVEUR_WEB], cwd=ROOT)
            webbrowser.open('http://localhost:8000/calculatrice_web.html')
        except Exception as e:
            messagebox.showerror('Erreur', f'Impossible de lancer la version web:\n{e}')

    def launch_web_scientifique(self):
        if not os.path.exists(SERVEUR_SCI):
            messagebox.showerror('Erreur', f'Serveur non trouvé: {SERVEUR_SCI}')
            return
        try:
            subprocess.Popen([PYTHON_EXE, SERVEUR_SCI], cwd=ROOT)
            webbrowser.open('http://localhost:8001/calculatrice_scientifique_web.html')
        except Exception as e:
            messagebox.showerror('Erreur', f'Impossible de lancer la version web scientifique:\n{e}')

if __name__ == '__main__':
    app = Launcher()
    app.mainloop()
