 # main.py — faqat sizning "books" papkangizdan ishlaydi
import os
import logging
from pathlib import Path
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# 📁 SIZNING PDF KITOBLARINGIZ JOYLAshgan papka
BOOKS_DIR = Path("books")  # ← "books" papkangiz shu nomda bo'lishi kerak

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! 👋\n"
        "Xush kelibsiz!\n\n"
        "Men sizga kerak bo‘lgan kitobning PDF formatini topib beruvchi yordamchiman.\n\n"
        "Iltimos, kitobning muallifi, nomi, yoki hatto bitta kalit so‘zini yozing —\n"
        "men sizga kerakli kitobni topishda yordam beraman. 📚✨"
    )

async def search_book(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip().lower()
    if len(query) < 2:
        await update.message.reply_text("🔎 Iltimos, kamida 2 ta belgi kiriting.")
        return

    # Faqat "books/" papkasidan qidirish
    found = []
    if BOOKS_DIR.exists():
        for pdf_path in BOOKS_DIR.glob("*.pdf"):
            # Fayl nomini ".pdf"siz, kichik harfda qilamiz
            clean_name = pdf_path.stem.lower()
            if query in clean_name:
                found.append(pdf_path)

    # Natijani yuborish
    if not found:
        await update.message.reply_text(
            f"❌ '{query}' bo'yicha hech narsa topilmadi.\n"
            "💡 Maslahat: Kitob nomining qismini yozing — masalan: *o'tkan*, *dunyo*, *sher*."
        )
    else:
        await update.message.reply_text(f"✅ Topildi: {len(found)} ta kitob")
        for book in found[:5]:  # Maks 5 ta
            try:
                await update.message.reply_document(
                    document=open(book, "rb"),
                    caption=f"📘 {book.stem}"
                )
            except Exception as e:
                logger.error(f"Xatolik: {book.name} — {e}")
                await update.message.reply_text(f"⚠️ '{book.name}' yuborilmadi.")

def main():
    # 🔑 TOKENNI O'RNATING!
    TOKEN = "8466793263:AAG2ThUoeyXMkSV0X1tbYv-Q67Ib78VRKho"  # 👈 SIZ O'Z TOKENINGIZNI QO'YING!

    # Agar "books" papkasi yo'q bo'lsa — yaratish
    if not BOOKS_DIR.exists():
        BOOKS_DIR.mkdir()
        print("📁 'books' papkasi yaratildi — PDF kitoblaringizni shu yerga tashlang.")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search_book))
    
    print("\n✅ Bot ishga tushdi!")
    print("📁 Faqat 'books' papkasidagi PDF kitoblarni qidiradi.")
    print("📥 PDF tashlang: Desktop/KitobBotim/books/")
    app.run_polling()

if __name__ == "__main__":
    main()