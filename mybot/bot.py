from telegram.ext import ApplicationBuilder, CommandHandler

TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"

async def start(update, context):
    await update.message.reply_text("🤖 Bot working successfully!")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("Bot is running...")
cd mybot
