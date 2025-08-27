import sqlite3
import discord
from discord.ext import commands
from utils.decorators import log_command

DB_FILE = "bot_data.db"

def get_stats(user_id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT xp, level, messages FROM xp WHERE user_id=?", (user_id,))
    row = c.fetchone()
    conn.close()
    return row

class Stats(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @log_command
    async def rank(self, ctx):
        stats = get_stats(ctx.author.id)
        if stats:
            xp, level, messages = stats
            await ctx.send(f"{ctx.author.display_name} | XP: {xp} | Level: {level} | Повідомлень: {messages}")
        else:
            await ctx.send("Немає даних про вас ще!")

    @commands.command()
    @log_command
    async def stats(self, ctx, member: discord.Member):
        stats = get_stats(member.id)
        if stats:
            xp, level, messages = stats
            await ctx.send(f"{member.display_name} | XP: {xp} | Level: {level} | Повідомлень: {messages}")
        else:
            await ctx.send("Немає даних про цього користувача!")

async def setup(bot):
    await bot.add_cog(Stats(bot))
