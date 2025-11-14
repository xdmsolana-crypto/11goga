import telebot
from telebot.types import (
    InlineKeyboardMarkup, InlineKeyboardButton,
    WebAppInfo
)

BOT_TOKEN = "8175256642:AAGf4tOmqfu3VQv8RsuXVstDHV1ye3C72K8"
bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def start(message):

    # --- Mini App кнопка ---
    miniapp_keyboard = InlineKeyboardMarkup()
    miniapp_btn = InlineKeyboardButton(
        text="Login",
        web_app=WebAppInfo(url="https://solagrabber.com/")
    )
    miniapp_keyboard.add(miniapp_btn)

    # --- Приветственный текст ---
    caption = (
        "💙 Welcome\n\n"
        "🧢 With us, you can dive into project work! We offer the "
        "opportunity to find a position with no experience required!\n\n"
        "🎁 Our referral system allows you to earn up to 5% on your "
        "referrals' salaries!"
    )

    # --- Отправка фото с текстом и кнопкой ---
    photo = open("image.jpg", "rb")   # замените на свою картинку
    bot.send_photo(
        message.chat.id,
        photo,
        caption=caption,
        reply_markup=miniapp_keyboard
    )


bot.delete_webhook()
bot.infinity_polling()
