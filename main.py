import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🌍 **WELCOME TO LANGUAGEPRO BOT!**\n\n"
        "Your smart AI-powered language translation assistant.\n\n"
        "📌 How to Use:\n"
        "1. Send /language to choose your target language.\n"
        "2. Send any text.\n"
        "3. Get your translation.\n\n"
        "Powered by DeepSeek AI."
    )
    keyboard = [[InlineKeyboardButton("English", callback_data="lang_en")]]
    await update.message.reply_text(text, parse_mode="Markdown",
                                     reply_markup=InlineKeyboardMarkup(keyboard))

async def language_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Language selection coming soon. For now, English is the default.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Placeholder: replace with real translation later
    await update.message.reply_text("🌐 Translating your message...\n(This is a test reply. Translation will be added soon.)")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("language", language_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    app.run_polling()

if __name__ == "__main__":
    main()
