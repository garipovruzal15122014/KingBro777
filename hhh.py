import random
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# База данных стран, столиц и достопримечательностей
COUNTRIES_DATA = {
    "Франция": {
        "capital": "Париж",
        "landmark": "Эйфелева башня"
    },
    "Италия": {
        "capital": "Рим",
        "landmark": "Колизей"
    },
    "Великобритания": {
        "capital": "Лондон",
        "landmark": "Биг-Бен"
    },
    "США": {
        "capital": "Вашингтон",
        "landmark": "Статуя Свободы"
    },
    "Япония": {
        "capital": "Токио",
        "landmark": "Фудзияма"
    },
    "Египет": {
        "capital": "Каир",
        "landmark": "Пирамиды Гизы"
    },
    "Австралия": {
        "capital": "Канберра",
        "landmark": "Сиднейский оперный театр"
    },
    "Бразилия": {
        "capital": "Бразилиа",
        "landmark": "Статуя Христа-Искупителя"
    },
    "Индия": {
        "capital": "Нью-Дели",
        "landmark": "Тадж-Махал"
    },
    "Россия": {
        "capital": "Москва",
        "landmark": "Красная площадь"
    },
    "Германия": {
        "capital": "Берлин",
        "landmark": "Бранденбургские ворота"
    },
    "Испания": {
        "capital": "Мадрид",
        "landmark": "Саграда Фамилия"
    },
    "Китай": {
        "capital": "Пекин",
        "landmark": "Великая Китайская стена"
    },
    "Канада": {
        "capital": "Оттава",
        "landmark": "Си-Эн Тауэр"
    },
    "Мексика": {
        "capital": "Мехико",
        "landmark": "Чичен-Ица"
    }
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /start"""
    welcome_text = """
    🇺🇳 Привет! Я бот-географ! 🌍
    
    Я могу:
    /country - Показать случайную страну с ее столицей и достопримечательностью
    /list - Показать список всех доступных стран
    /help - Показать справку
    
    Просто нажми /country чтобы начать!
    """
    await update.message.reply_text(welcome_text)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /help"""
    help_text = """
    📚 Справка по командам:
    
    /start - Начать работу с ботом
    /country - Получить случайную страну с информацией
    /list - Показать все страны в базе данных
    /help - Эта справка
    
    Бот выберет случайную страну и покажет:
    • Столицу страны
    • Известную достопримечательность
    """
    await update.message.reply_text(help_text)

async def list_countries(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /list - показывает все страны"""
    countries_list = "📋 Доступные страны:\n\n"
    for i, country in enumerate(COUNTRIES_DATA.keys(), 1):
        countries_list += f"{i}. {country}\n"
    
    countries_list += "\nИспользуйте /country чтобы выбрать случайную страну!"
    await update.message.reply_text(countries_list)

async def get_random_country(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /country - выдает случайную страну"""
    country = random.choice(list(COUNTRIES_DATA.keys()))
    capital = COUNTRIES_DATA[country]["capital"]
    landmark = COUNTRIES_DATA[country]["landmark"]
    
    response = f"""
🏛️ Страна: {country}
📍 Столица: {capital}
🎯 Достопримечательность: {landmark}

Хочешь еще одну страну? Нажми /country ещё раз!
    """
    await update.message.reply_text(response)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик текстовых сообщений"""
    text = update.message.text.lower()
    
    if any(word in text for word in ['привет', 'hello', 'hi', 'start']):
        await update.message.reply_text("Привет! Используй /country чтобы получить случайную страну!")
    elif any(word in text for word in ['страна', 'country']):
        await get_random_country(update, context)
    else:
        await update.message.reply_text(
            "Я не совсем понимаю. Используй /country чтобы получить случайную страну или /help для справки!"
        )

def main() -> None:
    """Основная функция запуска бота"""
    # Токен бота (замени на свой)
    BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
    
    # Создаем приложение
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Добавляем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("country", get_random_country))
    application.add_handler(CommandHandler("list", list_countries))
    
    # Добавляем обработчик текстовых сообщений
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Запускаем бота
    print("Бот запущен...")
    application.run_polling()

if __name__ == '__main__':
    main()
