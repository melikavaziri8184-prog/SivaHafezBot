#!/usr/bin/env python3
# Siva Hafez Bot — minimal Telegram bot using only Python's standard library.
# Set BOT_TOKEN as an environment variable. Never paste the token into this file or a chat.

import os
import json
import time
import urllib.parse
import urllib.request
from datetime import date

TOKEN = os.environ.get("BOT_TOKEN", "").strip()
CHANNEL_URL = "https://t.me/sivazums"
BOT_USERNAME = "SivaHafezBot"

if not TOKEN:
    raise SystemExit("Missing BOT_TOKEN environment variable.")

API = f"https://api.telegram.org/bot{TOKEN}/"

# Public-domain Hafez poetry. These are starter entries; the collection can be expanded.
FAL_HAFEZ = [
    {
        "title": "غزل: الا یا ایها الساقی",
        "poem": (
            "الا یا ایها الساقی ادر کأساً و ناولها\n"
            "که عشق آسان نمود اول ولی افتاد مشکل‌ها\n\n"
            "به بوی نافه‌ای کآخر صبا زان طره بگشاید\n"
            "ز تاب جعد مشکینش چه خون افتاد در دل‌ها\n\n"
            "مرا در منزل جانان چه امن عیش چون هر دم\n"
            "جرس فریاد می‌دارد که بربندید محمل‌ها\n\n"
            "به می سجاده رنگین کن گرت پیر مغان گوید\n"
            "که سالک بی‌خبر نبود ز راه و رسم منزل‌ها\n\n"
            "شب تاریک و بیم موج و گردابی چنین هایل\n"
            "کجا دانند حال ما سبکباران ساحل‌ها"
        ),
        "meaning": (
            "راهی که در پیش داری شاید در آغاز ساده به نظر برسد، اما برای رسیدن به خواسته‌ات "
            "صبر، آگاهی و پشتکار لازم است. از دشواری‌های مسیر نترس؛ قدم بعدی را با آرامش و "
            "فکر روشن بردار و از تجربه افراد دانا کمک بگیر."
        ),
    },
    {
        "title": "غزل: دوش دیدم که ملائک",
        "poem": (
            "دوش دیدم که ملائک در میخانه زدند\n"
            "گل آدم بسرشتند و به پیمانه زدند\n\n"
            "ساکنان حرم ستر و عفاف ملکوت\n"
            "با من راه‌نشین باده مستانه زدند\n\n"
            "آسمان بار امانت نتوانست کشید\n"
            "قرعه فال به نام من دیوانه زدند\n\n"
            "جنگ هفتاد و دو ملت همه را عذر بنه\n"
            "چون ندیدند حقیقت ره افسانه زدند\n\n"
            "شکر ایزد که میان من و او صلح افتاد\n"
            "صوفیان رقص‌کنان ساغر شکرانه زدند"
        ),
        "meaning": (
            "این فال یادآور ارزش پذیرش خود و نگاه مهربانانه‌تر به زندگی است. لازم نیست "
            "همه چیز را همین امروز حل کنی. با صداقت، فروتنی و امید پیش برو و اجازه نده "
            "قضاوت دیگران مسیرت را تعیین کند."
        ),
    },
    {
        "title": "غزل: اگر آن ترک شیرازی",
        "poem": (
            "اگر آن ترک شیرازی به دست آرد دل ما را\n"
            "به خال هندویش بخشم سمرقند و بخارا را\n\n"
            "بده ساقی می باقی که در جنت نخواهی یافت\n"
            "کنار آب رکن‌آباد و گلگشت مصلا را\n\n"
            "فغان کاین لولیان شوخ شیرین‌کار شهرآشوب\n"
            "چنان بردند صبر از دل که ترکان خوان یغما را\n\n"
            "ز عشق ناتمام ما جمال یار مستغنی است\n"
            "به آب و رنگ و خال و خط چه حاجت روی زیبا را\n\n"
            "من از آن حسن روزافزون که یوسف داشت دانستم\n"
            "که عشق از پرده عصمت برون آرد زلیخا را"
        ),
        "meaning": (
            "شور و اشتیاق وقتی زیباست که با خرد و شناخت همراه شود. در تصمیمی که برایت مهم "
            "است، تنها به هیجان لحظه تکیه نکن؛ خواسته قلبی‌ات را بشناس و برای آن قدمی "
            "واقع‌بینانه بردار."
        ),
    },
]

YALDA_MESSAGE = (
    "🍉 یلدات مبارک!\n\n"
    "در بلندترین شب سال، برایت دلی آرام، امیدی روشن و روزهایی پر از اتفاق‌های خوب آرزو می‌کنیم. "
    "باشد که پس از هر شب بلند، سپیده‌ای زیبا برسد.\n\n"
    "با مهر، سیوا 🌿"
)

MOTIVATION = [
    "قرار نیست همه مسیر را یک‌باره طی کنی؛ یک قدم کوچک و پیوسته هم پیشرفت است. 🌱",
    "امروز فرصت تازه‌ای برای شروعی آرام‌تر و آگاهانه‌تر است. به توانایی‌هایت فرصت بده. ✨",
    "ارزش تو فقط به نتیجه‌ها و نمره‌هایت وابسته نیست. با خودت مهربان باش. ❤️",
    "اگر امروز سخت گذشت، به معنی سخت ماندن همه روزهای آینده نیست. ادامه بده، آرام و پیوسته. 🌿",
    "گاهی بهترین تصمیم، مکث کوتاه و بعد برداشتن قدم بعدی است. تو می‌توانی. 💚",
]

FUN_FORTUNES = [
    "🍀 پیام شانس: امروز به یک فرصت کوچک توجه کن؛ شاید شروع یک اتفاق خوب باشد.",
    "🌙 پیام نیت: برای خواسته‌ات یک قدم واقعی و کوچک انتخاب کن.",
    "✨ پیام حال خوب: یک گفت‌وگوی خوب، یک لبخند یا چند دقیقه آرامش می‌تواند روزت را عوض کند.",
    "📚 فال دانشجویی: استمرار از مطالعه‌های پراکنده و طولانی‌مدت ارزشمندتر است؛ امروز یک کار را کامل کن.",
    "💌 پیام مهربانی: امروز به خودت همان‌قدر احترام بگذار که به دوستی عزیز احترام می‌گذاری.",
]

def api_call(method, payload=None):
    data = urllib.parse.urlencode(payload or {}).encode()
    req = urllib.request.Request(API + method, data=data)
    with urllib.request.urlopen(req, timeout=40) as response:
        return json.loads(response.read().decode("utf-8"))

def main_keyboard():
    return {
        "inline_keyboard": [
            [{"text": "📜 فال حافظ", "callback_data": "hafez"},
             {"text": "☀️ فال امروز", "callback_data": "today"}],
            [{"text": "🍉 فال ویژه یلدا", "callback_data": "yalda"},
             {"text": "💚 پیام انگیزشی", "callback_data": "motivation"}],
            [{"text": "✨ فال سرگرمی", "callback_data": "fun"},
             {"text": "📤 اشتراک‌گذاری ربات", "url": f"https://t.me/{BOT_USERNAME}"}],
            [{"text": "🌿 معرفی سیوا و عضویت در کانال", "url": CHANNEL_URL}],
        ]
    }

def send(chat_id, text, reply_markup=None):
    payload = {"chat_id": chat_id, "text": text}
    if reply_markup:
        payload["reply_markup"] = json.dumps(reply_markup, ensure_ascii=False)
    api_call("sendMessage", payload)

def pick_daily():
    return FAL_HAFEZ[date.today().toordinal() % len(FAL_HAFEZ)]

def pick_fun():
    return FUN_FORTUNES[date.today().toordinal() % len(FUN_FORTUNES)]

def handle_message(message):
    chat_id = message["chat"]["id"]
    text = (message.get("text") or "").strip()
    if text.startswith("/start"):
        welcome = (
            "سلام به همراه سیوا! 🌿\n\n"
            + YALDA_MESSAGE + "\n\n"
            "برای گرفتن فال یا دریافت یک پیام امیدبخش، یکی از گزینه‌های زیر را انتخاب کن."
        )
        send(chat_id, welcome, main_keyboard())
    elif text.startswith("/help"):
        send(chat_id, "برای استفاده از ربات، /start را بزن و از منوی اصلی گزینه دلخواهت را انتخاب کن.", main_keyboard())
    else:
        send(chat_id, "برای دیدن بخش‌های ربات، از منوی زیر استفاده کن. 🌱", main_keyboard())

def handle_callback(query):
    chat_id = query["message"]["chat"]["id"]
    message_id = query["message"]["message_id"]
    data = query.get("data", "")
    api_call("answerCallbackQuery", {"callback_query_id": query["id"]})

    if data == "hafez":
        item = FAL_HAFEZ[int(time.time()) % len(FAL_HAFEZ)]
        body = f"🌿 نیت کن و با آرامش بخوان...\n\n{item['title']}\n\n{item['poem']}\n\n🔎 تعبیر:\n{item['meaning']}\n\n— فال حافظ سیوا"
    elif data == "today":
        item = pick_daily()
        body = f"☀️ فال امروز تو\n\n{item['title']}\n\n{item['poem']}\n\n🔎 تعبیر امروز:\n{item['meaning']}"
    elif data == "yalda":
        item = FAL_HAFEZ[(date.today().toordinal() + 1) % len(FAL_HAFEZ)]
        body = f"{YALDA_MESSAGE}\n\n📜 فال ویژه یلدا\n\n{item['title']}\n\n{item['poem']}\n\n🔎 تعبیر:\n{item['meaning']}"
    elif data == "motivation":
        body = "💚 پیام امروز سیوا\n\n" + MOTIVATION[int(time.time()) % len(MOTIVATION)]
    elif data == "fun":
        body = "✨ فال سرگرمی سیوا\n\n" + pick_fun() + "\n\nاین بخش صرفاً برای سرگرمی و حال خوب است. 🌼"
    else:
        body = "از منوی اصلی یک گزینه انتخاب کن."
    share_url = "https://t.me/share/url?" + urllib.parse.urlencode({
        "url": f"https://t.me/{BOT_USERNAME}",
        "text": body[:700]
    })
    markup = {
        "inline_keyboard": [
            [{"text": "📤 اشتراک‌گذاری این پیام", "url": share_url}],
            [{"text": "🔙 بازگشت به منوی اصلی", "callback_data": "menu"}],
            [{"text": "🌿 کانال سیوا", "url": CHANNEL_URL}],
        ]
    }
    if data == "menu":
        send(chat_id, "به منوی اصلی فال‌گیر سیوا برگشتی. 🌿", main_keyboard())
    else:
        send(chat_id, body, markup)

def main():
    print("Siva Hafez Bot is running...")
    offset = None
    while True:
        try:
            params = {"timeout": 30}
            if offset is not None:
                params["offset"] = offset
            updates = api_call("getUpdates", params)
            for update in updates.get("result", []):
                offset = update["update_id"] + 1
                if "message" in update:
                    handle_message(update["message"])
                elif "callback_query" in update:
                    handle_callback(update["callback_query"])
        except Exception as exc:
            print("Temporary error:", exc)
            time.sleep(5)

if __name__ == "__main__":
    main()
