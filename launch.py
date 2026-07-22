import platform
import subprocess
import os
import sys

# 1. Détection et préparation du binaire Tailwind
binary = "./bin/tailwindcss-windows.exe" if platform.system() == "Windows" else "./bin/tailwindcss-linux"

if platform.system() != "Windows":
    os.chmod(binary, 0o755)

# 2. Définition des commandes
tailwind_cmd = [binary, "-i", "./static/src/input.css", "-o", "./static/dist/output.css", "--watch"]
django_cmd = [sys.executable, "manage.py", "runserver"]

print(f"--- Démarrage de l'environnement Django + Tailwind ({platform.system()}) ---")

processes = []
try:
    # 3. Lancement de Tailwind en tâche de fond
    tailwind_proc = subprocess.Popen(tailwind_cmd)
    processes.append(tailwind_proc)
    
    # 4. Lancement de Django (prend le contrôle du terminal principal)
    django_proc = subprocess.Popen(django_cmd)
    processes.append(django_proc)
    
    # On attend que l'un des processus s'arrête (généralement quand on fait Ctrl+C)
    django_proc.wait()

except KeyboardInterrupt:
    print("\nArrêt des serveurs...")
finally:
    # 5. Nettoyage : on s'assure de couper les deux processus proprement
    for proc in processes:
        if proc.poll() is None:  # Si le processus tourne encore
            proc.terminate()