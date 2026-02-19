from telegram.ext import ApplicationBuilder, CommandHandler

TOKEN = "8267438426:AAH_gSc_sWhi1YuBrux7apuG15LnxJKwDFc"

async def start(update, context):
    await update.message.reply_text("🤖 Bot working successfully!")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("Bot is running...")
app.run_polling()
