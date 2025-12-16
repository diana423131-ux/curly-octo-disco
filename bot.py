import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8395932177:AAHHnGxDzieNFitTTTSR0_alI9uEVGVZuKM"
bot = telebot.TeleBot(TOKEN, parse_mode="Markdown")

# FOTOĞRAFLAR (?dl=1)
START_PHOTO = "https://i.ibb.co/5hQL0cn0/frst-1.jpg?dl=1"
BUY_PHOTO = "https://i.ibb.co/VcT7ypyc/frst-2.jpg?dl=1"
FANTASY_MAIN = "https://i.ibb.co/1GrMYMDp/frst-3.jpg?dl=1"

FANTASY_PHOTOS = [
    "https://i.ibb.co/SXq1hp7w/y-1.jpg?dl=1",
    "https://i.ibb.co/ymyfr3wh/y-2.jpg?dl=1",  # ❌ buton yok
    "https://i.ibb.co/RpL3jJPt/y-3.jpg?dl=1",
    "https://i.ibb.co/RpBYvV92/y-4.jpg?dl=1",
    "https://i.ibb.co/XZxbs7v5/y-5.jpg?dl=1",
    "https://i.ibb.co/hFj7ysW5/y-6.jpg?dl=1",  # ❌ buton yok
    "https://i.ibb.co/mrL245w6/y-7.jpg?dl=1",
    "https://i.ibb.co/998jBw1p/y-8.jpg?dl=1",
]

SUPPORT_URL = "https://t.me/mxymn"

# START
@bot.message_handler(commands=["start"])
def start(message):
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton("👀 Preview", callback_data="preview1"),
        InlineKeyboardButton("💲 I want buy", callback_data="buy1"),
        InlineKeyboardButton("👙 Fantasy Shop", callback_data="fantasy"),
        InlineKeyboardButton("💬 Support", url=SUPPORT_URL),
    )
    bot.send_photo(
        message.chat.id,
        START_PHOTO,
        caption="*Welcome, fun!*",
        reply_markup=kb
    )

# CALLBACKS
@bot.callback_query_handler(func=lambda c: True)
def cb(call):
    cid = call.message.chat.id
    data = call.data

    if data == "home":
        start(call.message)

    elif data == "preview1":
        kb = InlineKeyboardMarkup(row_width=1)
        kb.add(
            InlineKeyboardButton("PREVIEW LINK 1", url="https://tinyurl.com/bdcta76b"),
            InlineKeyboardButton("💲 I want buy", callback_data="buy1"),
            InlineKeyboardButton("🏠 Home", callback_data="home"),
        )
        bot.send_message(cid, "Preview", reply_markup=kb)

    elif data == "buy1":
        kb = InlineKeyboardMarkup(row_width=1)
        products = [
            "🎬20$_   83 HD Video_ x01",
            "🎬25$_ 201 HD Video_ x02",
            "🎬40$_ 754 HD Video_ x03",
            "🖼20$_  1180 HD Photo_ x04",
            "🖼25$_  3311 HD Photo_ x05",
            "🖼40$_19970 HD Photo_ x06",
            "⭐️110$_ All in One_ x07",
            "💎200$_ All in One + PREMİUM 4K VİDEOS_ x08",
        ]
        for p in products:
            kb.add(InlineKeyboardButton(p, callback_data="crypto"))

        bot.send_photo(
            cid,
            BUY_PHOTO,
            caption="*✅️ Only crypto is preferred for security*",
            reply_markup=kb
        )

    elif data == "crypto":
        kb = InlineKeyboardMarkup(row_width=3)
        kb.add(
            InlineKeyboardButton("BTC", callback_data="btc"),
            InlineKeyboardButton("ETH", callback_data="eth"),
            InlineKeyboardButton("USDT", callback_data="usdt"),
            InlineKeyboardButton("USDC", callback_data="usdc"),
            InlineKeyboardButton("SOL", callback_data="sol"),
        )
        bot.send_message(
            cid,
            "*Please select a cryptocurrency below.*\n\n"
            "*ATTENTION❗️ Select the correct network and make sure you enter the address correctly.*",
            reply_markup=kb
        )

    elif data == "btc":
        send_address(cid, "BTC Adress:\n`bc1q2lk0jshhx9nmlrvqgpy9ex6ehajyjclheg5x30`")

    elif data == "eth":
        send_address(cid, "ETH Adress:\n`0x752a3E27503DB149d47C0CeE28F84c1323FfCE66`")

    elif data == "usdt":
        send_address(
            cid,
            "*USDT Adress:*\nSolana Chain:\n`D9JiFbg6XgcBYLaBCeuJpBw8bcjxzQdQs9nWCjAWhR6T`\n\n"
            "Ethereum Chain:\n`0x752a3E27503DB149d47C0CeE28F84c1323FfCE66`"
        )

    elif data == "usdc":
        send_address(
            cid,
            "*USDC Adress:*\nSolana Chain:\n`D9JiFbg6XgcBYLaBCeuJpBw8bcjxzQdQs9nWCjAWhR6T`\n\n"
            "Ethereum Chain:\n`0x752a3E27503DB149d47C0CeE28F84c1323FfCE66`"
        )

    elif data == "sol":
        send_address(cid, "*Solana Adress:*\n`D9JiFbg6XgcBYLaBCeuJpBw8bcjxzQdQs9nWCjAWhR6T`")

    elif data == "afterpay":
        kb = InlineKeyboardMarkup(row_width=1)
        kb.add(
            InlineKeyboardButton("💬 Support", url=SUPPORT_URL),
            InlineKeyboardButton("🏠 Home", callback_data="home"),
        )
        bot.send_message(
            cid,
            "*❗If you have made a payment, contact the support team and send them the code of the product you purchased and a ‼️ SCREENSHOT proving your payment, and provide the necessary address and other information.*\n\n*HAVE FUN!*",
            reply_markup=kb
        )

    elif data == "fantasy":
        bot.send_photo(
            cid,
            FANTASY_MAIN,
            caption="*❗After payment is made, your address and other information will be requested.*"
        )

        for i, url in enumerate(FANTASY_PHOTOS):
            # 2. ve 6. fotoğraflar (index 1 ve 5) → BUTON YOK
            if i in (1, 5):
                bot.send_photo(cid, url, caption="*700$*")
            else:
                kb = InlineKeyboardMarkup(row_width=1)
                kb.add(
                    InlineKeyboardButton("Preview 2", url="https://tinyurl.com/bd8v2bec"),
                    InlineKeyboardButton("continue to pay", callback_data="crypto"),
                    InlineKeyboardButton("💬 Support", url=SUPPORT_URL),
                )
                bot.send_photo(cid, url, caption="*700$*", reply_markup=kb)

def send_address(cid, text):
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(InlineKeyboardButton("➡️ Continue", callback_data="afterpay"))
    bot.send_message(cid, text, reply_markup=kb)

print("Bot çalışıyor...")
bot.polling(none_stop=True)