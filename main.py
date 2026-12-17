import os
from flask import Flask, request
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.environ.get("TOKEN")
WALLET = "TQTewZZr9nwMxKzxUquKvQoPfeqGcdqBnN"
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

products = {
    "oud": ("🌿 عود خليجي", "49$"),
    "oud_vip": ("🌿 عود خليجي VIP 👑", "79$"),
    "perfume": ("🌸 عطور", "29$"),
    "perfume_vip": ("🌸 عطور VIP 👑", "49$"),
    "books": ("📚 كتب رقمية", "35$"),
    "template": ("🍽️ قالب مطعم", "29$"),
    "template_vip": ("🍽️ قالب مطعم VIP 👑", "69$"),
}

@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup()
    for key, (name, price) in products.items():
        markup.add(InlineKeyboardButton(f"{name} - {price}", callback_data=key))
    bot.send_message(message.chat.id, "📦 اختار منتجك 👇\nChoose your product 👇\n\n🎁 VIP = هدية + فيديو 🎥 + دعم خاص + تحديثات مجانية 🔄", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def buy(call):
    name, price = products[call.data]
    num = ''.join(filter(str.isdigit, price))
    bot.send_message(call.message.chat.id, f"✅ اخترت: {name}\nYou chose: {name}\n\n💳 حول {num} USDT (TRC20) للمحفظة دي:\nSend {num} USDT (TRC20) to:\n`{WALLET}`\n\n⚠️ شبكة TRC20 بس\nبعد التحويل ارسل لقطة شاشة هنا")
    bot.answer_callback_query(call.id)

@app.route('/' + TOKEN, methods=['POST'])
def webhook():
    bot.process_new_updates([telebot.types.Update.de_json(request.stream.read().decode("utf-8"))])
    return "OK", 200

@app.route('/')
def home():
    return "البوت شغال!"

if __name__ == "__main__":
    bot.remove_webhook()
    bot.set_webhook(url=os.environ.get("RENDER_URL") + "/" + TOKEN)
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
