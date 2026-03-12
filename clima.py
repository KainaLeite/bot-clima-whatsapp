import requests
import os
from dotenv import load_dotenv

load_dotenv()  # Carrega as variáveis do arquivo .env

API_KEY = os.getenv("OPENWEATHER_API_KEY")
CIDADE = os.getenv("CIDADE", "Ametista do S")


def buscar_clima():
    """
    Busca os dados do clima atual e previsão para o dia
    Retorna um dicionário com todas as informações
    """
    url = "https://api.openweathermap.org/data/2.5/weather"

    # Parâmetros da requisição para a API
    parametros = {
        "q": CIDADE,
        "appid": API_KEY,
        "units": "metric",    # Temperatura em Celsius
        "lang": "pt_br"       # Descrição em português
    }

    try:
        resposta = requests.get(url, params=parametros)
        resposta.raise_for_status()  # Lança erro se a API retornar erro
        dados = resposta.json()

        # Extrai as informações que precisamos
        clima = {
            "cidade": dados["name"],
            "temperatura": round(dados["main"]["temp"]),
            "sensacao": round(dados["main"]["feels_like"]),
            "temp_min": round(dados["main"]["temp_min"]),
            "temp_max": round(dados["main"]["temp_max"]),
            "umidade": dados["main"]["humidity"],
            "descricao": dados["weather"][0]["description"].capitalize(),
            "vento": round(dados["wind"]["speed"] * 3.6),  # Converte m/s para km/h
            "chuva": "rain" in dados or "Rain" in dados.get("weather", [{}])[0].get("main", "")
        }

        return clima

    except requests.exceptions.ConnectionError:
        print("❌ Erro: Sem conexão com a internet.")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"❌ Erro na API: {e}")
        return None


def gerar_recomendacao(clima):
    """
    Gera uma recomendação personalizada baseada no clima
    """
    recomendacoes = []

    if clima["chuva"]:
        recomendacoes.append("☂️ Leve guarda-chuva hoje!")

    if clima["temperatura"] >= 30:
        recomendacoes.append("🥵 Dia muito quente! Beba bastante água.")
    elif clima["temperatura"] <= 15:
        recomendacoes.append("🧥 Está frio! Vista-se bem.")

    if clima["umidade"] >= 80:
        recomendacoes.append("💧 Umidade alta, pode parecer mais abafado.")

    if clima["vento"] >= 40:
        recomendacoes.append("💨 Vento forte! Cuidado com objetos soltos.")

    if not recomendacoes:
        recomendacoes.append("😊 Clima agradável hoje, aproveite o dia!")

    return " | ".join(recomendacoes)
