import os
import asyncio
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


async def setup_extensions():
    cogs = ["cogs.moderation", "cogs.xp_system", "cogs.stats", "cogs.fun"]
    for cog in cogs:
        await bot.load_extension(cog)


@bot.event
async def on_ready():
    print(f"[INFO] Bot is online! Logged in as {bot.user}")
    print(f"Invite URL: https://discord.com/api/oauth2/authorize?client_id={bot.user.id}&permissions=8&scope=bot")


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("❌ Я не знаю такої команди!")
    else:
        raise error


async def main():
    async with bot:
        await setup_extensions()
        await bot.start(TOKEN)

if __name__ == "__main__":
    asyncio.run(main())
