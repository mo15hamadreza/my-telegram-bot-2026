
import os
from flask import Flask, request
import telebot

TOKEN = os.environ["BOT_TOKEN"]

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "سلام! ربات با موفقیت فعال شد 😊")

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(message, "پیامت دریافت شد!")

@app.route("/", methods=["GET"])
def home():
    return "Bot is running!", 200

@app.route("/webhook", methods=["POST"])
def webhook():
    update = telebot.types.Update.de_json(
        request.get_data().decode("utf-8")
    )
    bot.process_new_updates([update])
    return "OK", 200

if os.getenv("RENDER_EXTERNAL_URL"):
    bot.set_webhook(
        url=os.getenv("RENDER_EXTERNAL_URL").rstrip("/") + "/webhook"
    )
