import telebot
import requests

BOT_TOKEN = "7301123598:AAGXPtGB1e2YhxJKKGi0ejMKK6qFApn_qNw"

API_URL = "5f829fb665db72e1fe34ea83ef3a2a9d"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start"])
def start_cmd(message):
    welcome = (
        "🔍 *Number Info Bot Activated!*\n\n"
        "Mujhe koi bhi *10 digit Indian mobile number* bhejo.\n"
        "Main uski details fetch kar dunga Mujhe ZEESHAN HACKER NA BANA YA HAI @SKYxDARK007.\n\n"
        "Example: `9876543210`"
    )
    bot.reply_to(message, welcome, parse_mode="Markdown")


@bot.message_handler(func=lambda m: True)
def handle_num(message):
    num = message.text.strip().replace(" ", "").replace("+91", "")

    if not num.isdigit() or len(num) != 10:
        bot.reply_to(message, "❌ *Invalid Number!*", parse_mode="Markdown")
        return

    loading = bot.reply_to(message, "🔄 *Fetching information...*", parse_mode="Markdown")

    try:
        url = API_URL.format(mob=num)
        r = requests.get(url, timeout=15)

        if r.status_code != 200:
            bot.edit_message_text("❌ Server error.", message.chat.id, loading.message_id)
            return

        data = r.json()

        results = data.get("data", [])

        if not results:
            bot.edit_message_text("❌ No data found.", message.chat.id, loading.message_id)
            return

        info = results[0]

        name = info.get("name", "N/A")
        fname = info.get("fname", "N/A")
        mobile = info.get("mobile", num)
        alt = info.get("alt", "N/A")
        address = info.get("address", "N/A")
        circle = info.get("circle", "N/A")

        result = (
            "✅ *Details Found!*\n\n"
            f"📱 *Number:* `{mobile}`\n"
            f"👤 *Name:* `{name}`\n"
            f"👨‍👦 *Father Name:* `{fname}`\n"
            f"📞 *Alt:* `{alt}`\n"
            f"🏙 *Circle:* `{circle}`\n"
            f"📍 *Address:* `{address}`\n"
        )

        bot.edit_message_text(result, message.chat.id, loading.message_id, parse_mode="Markdown")

    except Exception as e:
        print(e)
        bot.edit_message_text("❌ Unexpected error.", message.chat.id, loading.message_id)


print("🤖 Bot Running...")
bot.infinity_polling(none_stop=True)