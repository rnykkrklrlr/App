"""
╔══════════════════════════════════════════════════════╗
║           GREEN LEAF CBD — Bot Telegram              ║
║                                                      ║
║  🛍 Bouton BOUTIQUE  → Mini App Netlify              ║
║  🚘 Bouton LIVRAISON → @Levrksft                     ║
║  🏢 Bouton MEETUP    → @SFTMTP                       ║
╚══════════════════════════════════════════════════════╝

CONFIGURATION :
  1. Remplacez BOT_TOKEN par votre token (@BotFather)
  2. Lancez : python bot.py

INSTALLATION :
  pip install python-telegram-bot
"""

import logging
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
    MenuButtonWebApp,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# ╔══════════════════════════════════════╗
# ║         ⚙️  CONFIGURATION           ║
# ╚══════════════════════════════════════╝
BOT_TOKEN="8727245430:AAGURsYd8V79eadcCkSJ2r8hMMpvlFZ2Exg"      # Remplacez par votre token @BotFather
MINI_APP_URL = "https://app33fire33terps.netlify.app"
#	 ══════════════════════════════════════

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO
)
log = logging.getLogger(__name__)


# ══════════════════════════════════════════════════════
#  CLAVIER PRINCIPAL — 3 boutons
# ══════════════════════════════════════════════════════
def main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(
            text="🛍 BOUTIQUE 🛍",
            web_app=WebAppInfo(url=MINI_APP_URL)
        )],
        [InlineKeyboardButton(
            text="🚘 LIVRAISON 🚘",
            url="https://t.me/Levrksft"
        )],
        [InlineKeyboardButton(
            text="🏢 MEETUP 🏢",
            url="https://t.me/SFTMTP"
        )],
    ])


# ══════════════════════════════════════════════════════
#  /start — Affiche les 3 boutons + bouton menu permanent
# ══════════════════════════════════════════════════════
async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    await update.message.reply_text(
        f"👋 Bienvenue *{user.first_name}* !\n\n"
        "🌿 Choisissez une option ci-dessous :",
        parse_mode="Markdown",
        reply_markup=main_keyboard()
    )

    # Bouton permanent en bas du chat (ouvre la boutique en 1 tap)
    try:
        await ctx.bot.set_chat_menu_button(
            chat_id=update.effective_chat.id,
            menu_button=MenuButtonWebApp(
                text="🛍 Boutique",
                web_app=WebAppInfo(url=MINI_APP_URL)
            )
        )
    except Exception as e:
        log.warning(f"Menu button : {e}")


# ══════════════════════════════════════════════════════
#  Tous les autres messages → renvoie les 3 boutons
# ══════════════════════════════════════════════════════
async def fallback(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Choisissez une option :",
        reply_markup=main_keyboard()
    )


# ══════════════════════════════════════════════════════
#  LANCEMENT
# ══════════════════════════════════════════════════════
def main():
    log.info("Démarrage du bot...")
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, fallback))

    log.info("Bot actif !")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
