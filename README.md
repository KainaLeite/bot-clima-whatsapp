# Bot de Clima no Telegram      
 
Todo dia de manha voce recebe automaticamente a previsao do tempo da sua cidade direto no Telegram. O bot busca os dados na API do OpenWeatherMap e manda uma mensagem com temperatura, umidade, vento e uma dica do dia.

Esse foi meu primeiro projeto de automacao com Python.

## Como funciona

O script busca o clima da cidade configurada, monta uma mensagem e envia pro Telegram. Um agendador garante que isso aconteca todo dia no horario que voce definir, desde que o script esteja rodando.

## Exemplo de mensagem

```
Previsao do Tempo - Ametista do Sul

Temperatura: 22C
Max: 26C  |  Min: 18C
Sensacao: 23C

Clima: Nublado
Umidade: 78%
Vento: 14 km/h

Dica do dia: Clima agradavel hoje, aproveite o dia.
```

## Tecnologias

- Python 3
- OpenWeatherMap API para os dados do clima
- Telegram Bot API para o envio das mensagens
- schedule para o agendamento diario
- python-dotenv para gerenciar as credenciais

## Como rodar

Clone o repositorio e instale as dependencias:

```bash
pip install requests schedule python-dotenv
```

Renomeie o arquivo `.env.example` para `.env` e preencha com suas chaves:

```
OPENWEATHER_API_KEY=sua_chave
CIDADE=sua cidade
TELEGRAM_TOKEN=token do seu bot
TELEGRAM_CHAT_ID=seu id
```

Para pegar o token, crie um bot no Telegram pelo @BotFather. Para pegar o chat ID, mande uma mensagem pro seu bot e acesse:

```
https://api.telegram.org/botSEU_TOKEN/getUpdates
```

Depois so rodar:

```bash
py main.py
```

Para testar sem esperar o horario agendado, descomente a linha `executar_bot()` no final do `main.py`.

## Estrutura

```
bot-clima-whatsapp/
├── main.py          # junta tudo e agenda o envio
├── clima.py         # busca os dados na API
├── notificacao.py   # monta e envia a mensagem
├── .env.example     # modelo das variaveis de ambiente
└── README.md
```

O arquivo `.env` com as chaves reais nao esta no repositorio por seguranca.
