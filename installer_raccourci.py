import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

def create_desktop_shortcut():
    """Crée un raccourci sur le bureau"""
    try:
        import winshell
        from win32com.client import Dispatch
        
        # Chemin vers le bureau
        desktop = winshell.desktop()
        
        # Chemin vers le script Python
        script_path = os.path.join(os.getcwd(), "calculatrice_scientifique_gui.py")
        python_exe = sys.executable
        
        # Créer le raccourci
        shell = Dispatch('WScript.Shell')
        shortcut = shell.CreateShortCut(os.path.join(desktop, "Calculatrice Scientifique.lnk"))
        shortcut.Targetpath = python_exe
        shortcut.Arguments = f'"{script_path}"'
        shortcut.WorkingDirectory = os.getcwd()
        shortcut.Description = "Calculatrice Scientifique Python"
        shortcut.save()
        
        messagebox.showinfo("Succès", "Raccourci créé sur le bureau !")
        
    except ImportError:
        # Méthode alternative avec VBS
        create_vbs_shortcut()
    except Exception as e:
        messagebox.showerror("Erreur", f"Impossible de créer le raccourci: {e}")

def create_vbs_shortcut():
    """Crée un raccourci avec VBScript"""
    try:
        # Obtenir le chemin du bureau
        import os
        desktop = os.path.join(os.path.expanduser('~'), 'Desktop')
        
        # Script VBS pour créer le raccourci
        vbs_script = f'''
Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = "{desktop}\\Calculatrice Scientifique.lnk"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = "{sys.executable}"
oLink.Arguments = """"{os.path.join(os.getcwd(), "calculatrice_scientifique_gui.py")}""""
oLink.WorkingDirectory = "{os.getcwd()}"
oLink.Description = "Calculatrice Scientifique Python"
oLink.Save
'''
        
        # Écrire et exécuter le script VBS
        vbs_file = "create_shortcut.vbs"
        with open(vbs_file, 'w') as f:
            f.write(vbs_script)
        
        os.system(f'cscript "{vbs_file}"')
        os.remove(vbs_file)
        
        messagebox.showinfo("Succès", "Raccourci créé sur le bureau !")
        
    except Exception as e:
        messagebox.showerror("Erreur", f"Impossible de créer le raccourci: {e}")

def launch_calculator():
    """Lance la calculatrice scientifique"""
    try:
        script_path = os.path.join(os.getcwd(), "calculatrice_scientifique_gui.py")
        subprocess.Popen([sys.executable, script_path])
    except Exception as e:
        messagebox.showerror("Erreur", f"Impossible de lancer la calculatrice: {e}")

def main():
    # Interface pour créer le raccourci
    root = tk.Tk()
    root.title("🧮 Installateur Calculatrice Scientifique")
    root.geometry("400x200")
    root.configure(bg='#2c3e50')
    
    title_label = tk.Label(
        root, 
        text="🧮 Calculatrice Scientifique", 
        font=('Arial', 16, 'bold'),
        bg='#2c3e50',
        fg='white'
    )
    title_label.pack(pady=20)
    
    desc_label = tk.Label(
        root, 
        text="Créer un raccourci sur le bureau",
        font=('Arial', 12),
        bg='#2c3e50',
        fg='white'
    )
    desc_label.pack(pady=10)
    
    # Boutons
    button_frame = tk.Frame(root, bg='#2c3e50')
    button_frame.pack(pady=20)
    
    create_btn = tk.Button(
        button_frame,
        text="📌 Créer Raccourci Bureau",
        command=create_desktop_shortcut,
        bg='#27ae60',
        fg='white',
        font=('Arial', 10, 'bold'),
        padx=20,
        pady=10
    )
    create_btn.pack(side=tk.LEFT, padx=10)
    
    launch_btn = tk.Button(
        button_frame,
        text="🚀 Lancer Calculatrice",
        command=launch_calculator,
        bg='#3498db',
        fg='white',
        font=('Arial', 10, 'bold'),
        padx=20,
        pady=10
    )
    launch_btn.pack(side=tk.LEFT, padx=10)
    
    close_btn = tk.Button(
        button_frame,
        text="❌ Fermer",
        command=root.quit,
        bg='#e74c3c',
        fg='white',
        font=('Arial', 10, 'bold'),
        padx=20,
        pady=10
    )
    close_btn.pack(side=tk.LEFT, padx=10)
    
    root.mainloop()

if __name__ == "__main__":
    main()