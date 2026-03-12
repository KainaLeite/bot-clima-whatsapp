import schedule
import time
from clima import buscar_clima, gerar_recomendacao
from notificacao import montar_mensagem, enviar_telegram


def executar_bot():
    print("Buscando dados do clima...")
    clima = buscar_clima()

    if clima is None:
        print("Nao foi possivel buscar o clima. Tentando novamente mais tarde.")
        return

    print(f"Clima obtido: {clima['descricao']} em {clima['cidade']}")

    recomendacao = gerar_recomendacao(clima)
    mensagem = montar_mensagem(clima, recomendacao)

    print("Enviando mensagem no Telegram...")
    enviar_telegram(mensagem)


# -----------------------------------------------
# AGENDAMENTO — envia todo dia às 7h da manhã
# -----------------------------------------------
schedule.every().day.at("06:30").do(executar_bot)

print("Bot iniciado. Aguardando o horario agendado (06:30)...")
print("Para testar agora, descomente a linha executar_bot() no final do arquivo.\n")

# Para testar imediatamente, descomente a linha abaixo:
executar_bot()

# Loop que mantém o bot rodando
while True:
    schedule.run_pending()
    time.sleep(60)  # Verifica a cada 1 minuto
