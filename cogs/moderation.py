import discord
from discord.ext import commands
from utils.decorators import log_command

class Moderation(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @commands.has_permissions(kick_members=True)
    @log_command
    async def kick(self, ctx, member: discord.Member, *, reason=None):
        await member.kick(reason=reason)
        await ctx.send(f"{member} кікнуто!")

    @commands.command()
    @commands.has_permissions(ban_members=True)
    @log_command
    async def ban(self, ctx, member: discord.Member, *, reason=None):
        await member.ban(reason=reason)
        await ctx.send(f"{member} забанено!")

    @commands.command()
    @commands.has_permissions(manage_messages=True)
    @log_command
    async def clear(self, ctx, amount: int):
        deleted = await ctx.channel.purge(limit=amount)
        await ctx.send(f"🗑️ Видалено {len(deleted)} повідомлень", delete_after=5)

async def setup(bot):
    await bot.add_cog(Moderation(bot))
