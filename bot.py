import sys
import asyncio

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# ==== BOT SETTINGS ====
BOT_TOKEN = "8286083955:AAErF8Wrc3xnpbXqx7mxMeNdlDxCCqBGRUk"  # التوكن الجديد
OWNER_ID = 1642625466                                          # آيدي حسابك
# ======================

homework_list = []

# جدول الدروس
lesson_schedule = {
    "الأحد": ["إسلامية", "عربي", "رياضيات", "فيزياء", "فنية", "E"],
    "الإثنين": ["عربي", "رياضة", "رياضيات", "E", "أحياء", "اجتماعيات"],
    "الثلاثاء": ["E", "أخلاقية", "عربي", "رياضيات", "اجتماعيات", "فيزياء"],
    "الأربعاء": ["عربي", "أحياء", "رياضيات", "اجتماعيات", "كيمياء", "E"],
    "الخميس": ["E", "كيمياء", "إسلامية", "اجتماعيات", "رياضيات", "عربي"],
}

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("مرحباً! أنا بوت الواجبات. اكتب /help لمعرفة الأوامر.")

# Help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📘 الأوامر المتاحة:\n\n"
        "/add [الواجب] - لإضافة واجب (للمالك فقط)\n"
        "/remove [رقم] - لحذف واجب برقم القائمة (للمالك فقط)\n"
        "/view - لعرض جميع الواجبات\n"
        "/schedule - لعرض جدول الدروس\n"
        "/help - لإظهار هذه الرسالة"
    )
    await update.message.reply_text(text)

# Add homework
async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("🚫 فقط المالك يمكنه إضافة واجبات.")
        return
    if context.args:
        hw = " ".join(context.args)
        homework_list.append(hw)
        await update.message.reply_text(f"✅ تم إضافة الواجب: {hw}")
    else:
        await update.message.reply_text("❗ اكتب الواجب بعد /add")

# Remove homework
async def remove(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("🚫 فقط المالك يمكنه حذف واجبات.")
        return
    if context.args and context.args[0].isdigit():
        index = int(context.args[0]) - 1
        if 0 <= index < len(homework_list):
            removed = homework_list.pop(index)
            await update.message.reply_text(f"🗑️ تم حذف الواجب: {removed}")
        else:
            await update.message.reply_text("❌ رقم الواجب غير صحيح.")
    else:
        await update.message.reply_text("❗ اكتب رقم الواجب بعد /remove")

# View homework
async def view(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if homework_list:
        text = "📚 قائمة الواجبات:\n"
        for i, hw in enumerate(homework_list, start=1):
            text += f"{i}. {hw}\n"
        await update.message.reply_text(text)
    else:
        await update.message.reply_text("لا توجد واجبات حالياً ✅")

# Show schedule
async def schedule(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "📅 جدول الدروس:\n\n"
    for day, subjects in lesson_schedule.items():
        text += f"📌 {day}:\n"
        for subj in subjects:
            text += f" - {subj}\n"
        text += "\n"
    await update.message.reply_text(text)

# Main
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("add", add))
    app.add_handler(CommandHandler("remove", remove))
    app.add_handler(CommandHandler("view", view))
    app.add_handler(CommandHandler("schedule", schedule))

    print("🚀 البوت يعمل الآن...")
    app.run_polling()

if __name__ == "__main__":
    main()
