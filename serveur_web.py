"""
Serveur web simple pour tester l'interface web de la calculatrice
"""

import http.server
import socketserver
import webbrowser
import os
import threading
import time

def demarrer_serveur():
    """Démarre un serveur web local pour l'interface web"""
    
    PORT = 8000
    
    # Changer vers le répertoire du projet
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Créer le serveur
    Handler = http.server.SimpleHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print(f"🌐 Serveur web démarré sur http://localhost:{PORT}")
            print(f"📱 Interface web accessible à : http://localhost:{PORT}/calculatrice_web.html")
            print("🔄 Appuyez sur Ctrl+C pour arrêter le serveur")
            
            # Ouvrir automatiquement le navigateur après 1 seconde
            def ouvrir_navigateur():
                time.sleep(1)
                webbrowser.open(f"http://localhost:{PORT}/calculatrice_web.html")
            
            threading.Thread(target=ouvrir_navigateur, daemon=True).start()
            
            # Démarrer le serveur
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 Serveur web arrêté")
    except Exception as e:
        print(f"❌ Erreur lors du démarrage du serveur : {e}")

if __name__ == "__main__":
    demarrer_serveur()