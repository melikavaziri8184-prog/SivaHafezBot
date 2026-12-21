#!/usr/bin/env python3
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


# Load Hafez poems
DATA_FILE = os.path.join(os.path.dirname(__file__), "Faals.json")

with open(DATA_FILE, "r", encoding="utf-8") as file:
    raw_faals = json.load(file)

FAL_HAFEZ = []

for item in raw_faals:
    poem = item.get("poem", "")
    meaning = item.get("interpretation", "")

    if poem and meaning:
        FAL_HAFEZ.append({
            "title": "غزل حافظ",
            "poem": poem.strip(),
            "meaning": meaning.strip()
        })

if not FAL_HAFEZ:
    raise ValueError("No Hafez poems found in Faals.json")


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
    "📚 فال دانشجویی: استمرار از مطالعه‌های پراکنده ارزشمندتر است؛ امروز یک کار را کامل کن.",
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
    data = query.get("data", "")

    api_call("answerCallbackQuery", {"callback_query_id": query["id"]})

    if data == "hafez":
        item = FAL_HAFEZ[int(time.time()) % len(FAL_HAFEZ)]
        body = (
            f"🌿 نیت کن و با آرامش بخوان...\n\n"
            f"{item['title']}\n\n{item['poem']}\n\n"
            f"🔎 تعبیر:\n{item['meaning']}\n\n— فال حافظ سیوا"
        )

    elif data == "today":
        item = pick_daily()
        body = (
            f"☀️ فال امروز تو\n\n{item['title']}\n\n"
            f"{item['poem']}\n\n🔎 تعبیر امروز:\n{item['meaning']}"
        )

    elif data == "yalda":
        item = FAL_HAFEZ[(date.today().toordinal() + 1) % len(FAL_HAFEZ)]
        body = (
            f"{YALDA_MESSAGE}\n\n📜 فال ویژه یلدا\n\n"
            f"{item['title']}\n\n{item['poem']}\n\n"
            f"🔎 تعبیر:\n{item['meaning']}"
        )

    elif data == "motivation":
        body = "💚 پیام امروز سیوا\n\n" + MOTIVATION[int(time.time()) % len(MOTIVATION)]

    elif data == "fun":
        body = (
            "✨ فال سرگرمی سیوا\n\n" + pick_fun()
            + "\n\nاین بخش صرفاً برای سرگرمی و حال خوب است. 🌼"
        )

    elif data == "menu":
        send(chat_id, "به منوی اصلی فال‌گیر سیوا برگشتی. 🌿", main_keyboard())
        return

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
