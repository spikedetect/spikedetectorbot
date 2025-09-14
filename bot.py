import telebot

BOT_TOKEN = "8227592360:AAGKE-mSLhfKDkabDpnCm2Pogh5ne5hm_No"
USDT_ADDRESS = "TDdJ8d8GjvdFZxPh4UHgbz34h3CD5CufJB"
BTC_ADDRESS = "1BBzVxQ7a5H7tgTH5KtDZCzneGNSrcKnNm"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "🚀 Welcome to Wave X Spike Detector Bot!\n\n"
        "💎 Price: $30\n"
        "📥 Pay using USDT (TRC20) or BTC.\n\n"
        "Click 'Buy Spike Detector' below to get started."
    )
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row('💰 Buy Spike Detector', '📩 Contact Admin')
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == '💰 Buy Spike Detector')
def buy_spike_detector(message):
    pay_text = (
        "💳 *Payment Details:*\n\n"
        f"USDT (TRC20): `{USDT_ADDRESS}`\n"
        f"BTC: `{BTC_ADDRESS}`\n\n"
        "📤 After payment, send a screenshot here.\n"
        "✅ Admin will confirm and send your file."
    )
    bot.send_message(message.chat.id, pay_text, parse_mode="Markdown")

@bot.message_handler(func=lambda message: message.text == '📩 Contact Admin')
def contact_admin(message):
    bot.send_message(message.chat.id, "📞 Contact Admin: @YourUsername")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    bot.forward_message(chat_id=YOUR_ADMIN_CHAT_ID, from_chat_id=message.chat.id, message_id=message.message_id)
    bot.send_message(message.chat.id, "📩 Screenshot received! Admin will confirm soon.")

print("Bot is running...")
bot.infinity_polling()
