from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))

homework_list = []

async def add_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("❌ Only the owner can add homework.")
        return
    if not context.args:
        await update.message.reply_text("Usage: /add <homework>")
        return
    homework = " ".join(context.args)
    homework_list.append(homework)
    await update.message.reply_text(f"✅ Added: {homework}")

async def remove_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("❌ Only the owner can remove homework.")
        return
    if not context.args:
        await update.message.reply_text("Usage: /remove <homework>")
        return
    homework = " ".join(context.args)
    try:
        homework_list.remove(homework)
        await update.message.reply_text(f"🗑 Removed: {homework}")
    except ValueError:
        await update.message.reply_text("⚠️ That homework was not found.")

async def view_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not homework_list:
        await update.message.reply_text("📭 No homework available.")
    else:
        text = "📚 Homework list:\n\n" + "\n".join(f"- {hw}" for hw in homework_list)
        await update.message.reply_text(text)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🤖 Bot Commands:\n"
        "/add <text> – Add homework (Owner only)\n"
        "/remove <text> – Remove homework (Owner only)\n"
        "/view – Show homework list\n"
        "/schedule – Show weekly lesson schedule\n"
        "/help – Show this help message"
    )
    await update.message.reply_text(text)

async def schedule_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    schedule = """Weekly Schedule:

Sunday:
- اسلاميه
- عربي
- رياضيات
- فيزياء
- فنيه
- E

Monday:
- عربي
- رياضه
- رياضيات
- E
- احياء
- اجتماعيات

Tuesday:
- E
- اخلاقيه
- عربي
- رياضيات
- اجتماعيات
- فيزياء

Wednesday:
- عربي
- احياء
- رياضيات
- اجتماعيات
- كيمياء
- E

Thursday:
- E
- كيمياء
- اسلاميه
- اجتماعيات
- رياضيات
- عربي
"""
    await update.message.reply_text(schedule)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("add", add_command))
    app.add_handler(CommandHandler("remove", remove_command))
    app.add_handler(CommandHandler("view", view_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("schedule", schedule_command))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
