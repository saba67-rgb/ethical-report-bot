from telegram import ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
import os

# گرفتن توکن و آیدی از متغیرهای سرور
TOKEN = os.getenv("TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

# کیبورد گزارش
keyboard = [
    ["🚫 توهین", "🚫 مزاحمت"],
    ["🚫 محتوای نامناسب"],
    ["✍ توضیح آزاد"]
]

markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def start(update, context):
    update.message.reply_text(
        "سلام 🌸\n"
        "این ربات برای گزارش تخلفات کانال طراحی شده.\n"
        "گزارش‌ها کاملاً ناشناس هستند.\n\n"
        "لطفاً نوع گزارش را انتخاب کنید:",
        reply_markup=markup
    )
  def handle_report(update, context):
    text = update.message.text

    # ارسال گزارش فقط به ادمین (بدون نام کاربر)
    context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"🚨 گزارش جدید دریافت شد:\n\n{text}"
    )

    update.message.reply_text(
        "✅ گزارش شما ثبت شد.\n"
        "از همکاری شما سپاسگزاریم 🌱"
    )

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_report))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
