import discord
from discord.ext import commands
from discord.ext.commands import Context

class Admin(commands.Cog, name="admin"):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command(name="set_output", description="Set the output channel for notifications")
    async def set_output(self, context: Context):
        # if making a web request, see https://discordpy.readthedocs.io/en/stable/faq.html#how-do-i-make-a-web-request
        await context.send("henlo")

async def setup(bot: commands.Cog):
    await bot.add_cog(Admin(bot))