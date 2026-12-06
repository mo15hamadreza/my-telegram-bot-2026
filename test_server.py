import os
import telebot
from telebot.types import ReplyKeyboardMarkup

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is not configured")

bot = telebot.TeleBot(TOKEN)

kb_main = ReplyKeyboardMarkup(
    resize_keyboard=True,
    row_width=2
)
kb_main.add("دلار", "یورو", "ارتباط با ما")


@bot.message_handler(commands=['start'])
def welcome(message):
    bot.send_message(
        message.chat.id,
        "سلام! خوشحالیم که در خدمتتون هستیم 🌹",
        reply_markup=kb_main
    )


@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if message.text == "دلار":
        bot.reply_to(message, "قیمت دلار به‌زودی اعلام می‌شود.")
    elif message.text == "یورو":
        bot.reply_to(message, "قیمت یورو به‌زودی اعلام می‌شود.")
    elif message.text == "ارتباط با ما":
        bot.reply_to(message, "راه ارتباطی: @YourUsername")
    else:
        bot.reply_to(message, "لطفاً از دکمه‌های منو استفاده کنید.")


bot.infinity_polling()
