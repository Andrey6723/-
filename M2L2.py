import telebot
import os
import random
    
# Инициализация бота с использованием его токена
bot = telebot.TeleBot("8490652411:AAELrvbKcnufqpGhvJCUak_4f3T9Tv5fwuI")

mem_count = 0

@bot.message_handler(commands=['photo'])
def send_my_photo(message):
    with open("i .webp", "rb") as f:
        bot.send_photo(message.chat.id, f)
@bot.message_handler(commands=['mem'])
def send_mem(message):
    global mem_count
    lst = os.listdir('images1')

    with open(f'images1/{random.choice(lst)}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)
    mem_count += 1      

@bot.message_handler(commands=["poll"])
def create_poll(message):
    bot.send_message(message.chat.id, "Экология")
    answer_options = ["Бумажная салфетка", "Пластиковая бутылка", "Жестянная банка", "Кожура от мандарина"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Что из этого разлагается дольше всего?",
        options=answer_options,
        type="quiz",
        correct_option_id=1,
        is_anonymous=False,
    )

    answer_options = ["Они взрывоопасны", "Они не разлагаются", "Могут вызвать пожар", "Содержат токсичные металлы"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Почему батарейки нельзя выбрасывать в общий мусор?",
        options=answer_options,
        type="quiz",
        correct_option_id=3,
        is_anonymous=False,
    )

    answer_options = ["Сжигание", "Захоронение", "Сокращение потребеления", "Переработка"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Какой способ борьбы против мусора самый эффективный?",
        options=answer_options,
        type="quiz",
        correct_option_id=2,
        is_anonymous=False,
    )

    answer_options = ["Каменный уголь", "Природный газ", "Атомная энергия", "Солнечный свет"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Что из этого является возобновляемым источником энергии?",
        options=answer_options,
        type="quiz",
        correct_option_id=3,
        is_anonymous=False,
    )

    answer_options = ["100 лет", "10 лет", "250 лет", "500 лет"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Сколько разлагается пластиковая бутылка?",
        options=answer_options,
        type="quiz",
        correct_option_id=3,
        is_anonymous=False,
    )

    answer_options = ["Уголь", "Солнце", "Ветер"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Что НЕ является востоновляемым источником энергии?",
        options=answer_options,
        type="quiz",
        correct_option_id=0,
        is_anonymous=False,
    )

    answer_options = ["Сжигание мусора", "Захронение", "Превращение отходов в новые вещи"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Что такое вторичная переработка?",
        options=answer_options,
        type="quiz",
        correct_option_id=2,
        is_anonymous=False,
    )

    answer_options = ["Дают тень", "Красиво", "Очищают воздух"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Главная польза от деревьев в городе?",
        options=answer_options,
        type="quiz",
        correct_option_id=2,
        is_anonymous=False,
    )

    answer_options = ["Очистки от овощей", "Жестяная банка", "Пластиковый пакет"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Что из этого органические отходы?",
        options=answer_options,
        type="quiz",
        correct_option_id=0,
        is_anonymous=False,
    )

    answer_options = ["Закопать в земле", "Сдать в спец. пункт утилизации", "Выбросить в мусорный бак"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Куда девать старую электронику?",
        options=answer_options,
        type="quiz",
        correct_option_id=1,
        is_anonymous=False,
    )

# Обработчик команды '/start' и '/hello'
@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    bot.reply_to(message, f'Привет! Я бот {bot.get_me().first_name}!')

# Запуск бота
bot.polling()