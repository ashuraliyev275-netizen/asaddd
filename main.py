import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

from telegram import MenuButtonWebApp, WebAppInfo
from telegram.ext import Application, CommandHandler

TOKEN = os.environ["TOKEN"]
URL = "https://ashuraliyev275-netizen.github.io/asaddd/?v=9"


class Sahifa(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()

    do_HEAD = do_GET


def veb_server():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Sahifa).serve_forever()


async def start(update, context):
    await update.message.reply_text("«Ilovani ochish» tugmasini bosing.")


async def tugma(app):
    await app.bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp("Ilovani ochish", WebAppInfo(URL)))


threading.Thread(target=veb_server, daemon=True).start()
app = Application.builder().token(TOKEN).post_init(tugma).build()
app.add_handler(CommandHandler("start", start))
print("Bot ishga tushdi...", flush=True)
app.run_polling()
