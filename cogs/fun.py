import random
from discord.ext import commands
from utils.decorators import log_command

class Fun(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @log_command
    async def roll(self, ctx, dice: str = "1d6"):
        try:
            rolls, limit = map(int, dice.lower().split('d'))
            result = sum(random.randint(1, limit) for _ in range(rolls))
            await ctx.send(f"🎲 Результат: {result}")
        except:
            await ctx.send("❌ Формат: NdM (наприклад, 2d6)")

    @commands.command()
    @log_command
    async def advice(self, ctx):
        tips = [
            "Вір у себе!",
            "Не забувай робити перерви.",
            "Пий більше води.",
            "Навчайся щодня по трохи.",
            "Не бійся пробувати нове!"
        ]
        await ctx.send(random.choice(tips))

    @commands.command()
    @log_command
    async def hello(self, ctx):
        await ctx.send(f"Привіт, {ctx.author.display_name}!")

async def setup(bot):
    await bot.add_cog(Fun(bot))
