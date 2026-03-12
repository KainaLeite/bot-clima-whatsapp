# 🌦️ Bot de Clima no WhatsApp

Bot em Python que envia automaticamente a previsão do tempo todo dia no WhatsApp!

## 📸 Exemplo de mensagem recebida

```
🌤️ Previsão do Tempo — São Paulo

🌡️ Temperatura: 24°C
🔼 Máx: 28°C  |  🔽 Mín: 19°C
🤔 Sensação: 25°C

🌥️ Clima: Nublado com pancadas de chuva
💧 Umidade: 75%
💨 Vento: 18 km/h

📌 Dica do dia:
☂️ Leve guarda-chuva hoje!

Bot criado com Python 🐍
```

## 🛠️ Tecnologias usadas

- **Python 3.8+**
- **OpenWeatherMap API** — dados do clima
- **Twilio API** — envio de WhatsApp
- **schedule** — agendamento automático

## 🚀 Como rodar o projeto

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/bot-clima-whatsapp
cd bot-clima-whatsapp
```

### 2. Instale as dependências
```bash
pip install requests twilio schedule python-dotenv
```

### 3. Configure as credenciais

Copie o arquivo de exemplo e preencha com suas chaves:
```bash
cp .env.example .env
```

**Onde conseguir as chaves:**
- **OpenWeatherMap:** https://openweathermap.org/api (gratuito)
- **Twilio:** https://www.twilio.com/ (sandbox gratuito)

### 4. Configure o Sandbox do Twilio

1. Acesse o console da Twilio
2. Vá em **Messaging > Try it out > Send a WhatsApp message**
3. Envie a mensagem de ativação do sandbox para o número indicado
4. Pronto! Seu número está conectado

### 5. Rode o bot
```bash
python main.py
```

Para testar imediatamente (sem esperar as 7h), descomente a linha `executar_bot()` no `main.py`.

## 📁 Estrutura do projeto

```
bot-clima-whatsapp/
├── main.py          # Arquivo principal + agendamento
├── clima.py         # Busca dados da API do clima
├── notificacao.py   # Envia mensagem no WhatsApp
├── .env             # Suas credenciais (NÃO suba no GitHub!)
├── .env.example     # Modelo do .env
└── README.md
```

## ⚠️ Importante

Nunca suba o arquivo `.env` para o GitHub! Adicione-o ao `.gitignore`:
```
.env
```
