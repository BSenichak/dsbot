import sqlite3
from discord.ext import commands
from utils.decorators import log_command

DB_FILE = "bot_data.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS xp (
                    user_id INTEGER PRIMARY KEY,
                    xp INTEGER DEFAULT 0,
                    level INTEGER DEFAULT 1,
                    messages INTEGER DEFAULT 0
                )''')
    conn.commit()
    conn.close()

def add_xp(user_id, amount=10):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT xp, level FROM xp WHERE user_id=?", (user_id,))
    row = c.fetchone()
    if row:
        xp, level = row
        xp += amount
        new_level = level
        if xp >= level * 100:
            new_level += 1
        c.execute("UPDATE xp SET xp=?, level=?, messages=messages+1 WHERE user_id=?", (xp, new_level, user_id))
    else:
        c.execute("INSERT INTO xp (user_id, xp, level, messages) VALUES (?, ?, ?, ?)", (user_id, amount, 1, 1))
    conn.commit()
    conn.close()

class XPSystem(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        init_db()

    @commands.Cog.listener()
    @log_command
    async def on_message(self, message):
        if message.author.bot:
            return
        add_xp(message.author.id)

async def setup(bot):
    await bot.add_cog(XPSystem(bot))
