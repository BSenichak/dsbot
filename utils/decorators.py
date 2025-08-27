import functools
import datetime
from discord.ext import commands

# Декоратор для логування команд
def log_command(func):
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        ctx = args[1]  # self, ctx, ...
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{now}] [COMMAND] {ctx.author} викликав {func.__name__}")
        return await func(*args, **kwargs)
    return wrapper

# Декоратор для відлову невідомих команд у Cog
def catch_unknown_command(func):
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except commands.CommandNotFound:
            ctx = args[1]  # self, ctx, ...
            await ctx.send("❌ Я не знаю такої команди!")
    return wrapper
