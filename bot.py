import telebot
from openai import OpenAI

# Токен бота от @BotFather
BOT_TOKEN = "7623204617:AAFgbNYSAN56B-3-fzL8TJd7fwimwcut0Xo"
# Ключ от OpenRouter
OPENROUTER_API_KEY = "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"

# Настраиваем клиента для OpenRouter API
openrouter_client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

# Создаем бота
bot = telebot.TeleBot(BOT_TOKEN)

def ask_deepseek(question):
    """
    Функция для запроса к DeepSeek через OpenRouter
    """
    try:
        response = openrouter_client.chat.completions.create(
            model="deepseek/deepseek-chat-v3",  # Модель DeepSeek!
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Always respond in Russian."},
                {"role": "user", "content": question},
            ],
            max_tokens=1000,
            temperature=0.7,
            stream=False
        )
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Извините, произошла ошибка: {str(e)}"

# Обработчик команд /start и /help
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = """
🤖 Привет! Я AI-бот, работающий на нейросети **DeepSeek**!

Напиши мне что-нибудь, и я постараюсь дать развернутый ответ.

"""
    bot.reply_to(message, welcome_text)

# Обработчик всех текстовых сообщений
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    # Показываем, что бот печатает
    bot.send_chat_action(message.chat.id, 'typing')
    
    # Получаем ответ от DeepSeek
    ai_response = ask_deepseek(message.text)
    
    # Отправляем ответ пользователю
    bot.reply_to(message, ai_response)

# Запускаем бота
if __name__ == "__main__":
    print("🟢 Бот запущен и готов к работе!")
    print("🧠 Используется DeepSeek v3.1")
    print("💬 Напиши своему боту в Telegram...")
    bot.infinity_polling()