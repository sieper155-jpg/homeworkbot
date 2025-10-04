from flask import Flask
import threading
import asyncio
import bot  # replace with your bot file name (bot.py)

app = Flask(__name__)

@app.route("/")
def home():
    return "Homework Bot is running!"

# Run your Telegram bot in a separate thread
def run_bot():
    asyncio.run(bot.main())  # make sure your bot has async main()

threading.Thread(target=run_bot).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
