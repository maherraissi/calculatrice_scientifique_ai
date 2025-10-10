"""
Serveur web pour l'interface scientifique
Démarre un serveur local pour accéder à la calculatrice scientifique web
"""

import http.server
import socketserver
import webbrowser
import os
import threading
import time

def demarrer_serveur_scientifique():
    """Démarre un serveur web local pour l'interface scientifique"""
    
    PORT = 8001
    
    # Changer vers le répertoire du projet
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Créer le serveur
    Handler = http.server.SimpleHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print(f"🔬 Serveur scientifique démarré sur http://localhost:{PORT}")
            print(f"🌐 Interface scientifique : http://localhost:{PORT}/calculatrice_scientifique_web.html")
            print(f"📱 Interface simple : http://localhost:{PORT}/calculatrice_web.html")
            print("🔄 Appuyez sur Ctrl+C pour arrêter le serveur")
            
            # Ouvrir automatiquement le navigateur après 1 seconde
            def ouvrir_navigateur():
                time.sleep(1)
                webbrowser.open(f"http://localhost:{PORT}/calculatrice_scientifique_web.html")
            
            threading.Thread(target=ouvrir_navigateur, daemon=True).start()
            
            # Démarrer le serveur
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 Serveur scientifique arrêté")
    except Exception as e:
        print(f"❌ Erreur lors du démarrage du serveur : {e}")

if __name__ == "__main__":
    demarrer_serveur_scientifique()