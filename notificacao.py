import os
import requests
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def montar_mensagem(clima, recomendacao):
    mensagem = f"""Previsao do Tempo - {clima['cidade']}

Temperatura: {clima['temperatura']}C
Max: {clima['temp_max']}C  |  Min: {clima['temp_min']}C
Sensacao: {clima['sensacao']}C

Clima: {clima['descricao']}
Umidade: {clima['umidade']}%
Vento: {clima['vento']} km/h

Dica do dia: {recomendacao}"""

    return mensagem


def enviar_telegram(mensagem):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

    dados = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": mensagem
    }

    try:
        resposta = requests.post(url, data=dados)
        resposta.raise_for_status()
        print("Mensagem enviada com sucesso.")
        return True

    except Exception as e:
        print(f"Erro ao enviar mensagem: {e}")
        return False
