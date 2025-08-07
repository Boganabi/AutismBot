# https://discordpy.readthedocs.io/en/stable/api.html

import discord
import logging

from discord import app_commands
from discord.ext import commands

from dotenv import load_dotenv
import os

DEV_GUILD = discord.Object(id=guild_id_here)

# inherit from base discord client class
class Client(commands.Bot):

    def __init__(self, *, intents: discord.Intents):
        super().__init__(
            command_prefix=commands.when_mentioned_or("!"),
            intents=intents,
            help_command=None,
        )

        # tree to store possible commands
        # self.tree = app_commands.CommandTree(self)

    async def load_cogs(self):
        # this code borrowed from https://github.com/kkrypt0nn/Python-Discord-Bot-Template/blob/main/bot.py
        for file in os.listdir(f"{os.path.realpath(os.path.dirname(__file__))}/cogs"):
            if file.endswith(".py"):
                extension = file[:-3]
                try:
                    await self.load_extension(f"cogs.{extension}")
                    print(f"Loaded extension {extension}")
                except Exception as e:
                    exception = f"{type(e).__name__}: {e}"
                    print(f"Failed to load extension {extension} with error {exception}")

    async def setup_hook(self):
        # # copy global commands
        # self.tree.copy_global_to(guild=DEV_GUILD)

        # # print("adding command:", command_list.set_output)
        # # self.tree.add_command(command_list.set_output)
        # await self.tree.sync(guild=DEV_GUILD)
        # print("Commands synced!")
        # cmds = await self.tree.fetch_commands(guild=DEV_GUILD)
        # print(cmds)

        await self.load_cogs()
        self.tree.copy_global_to(guild=DEV_GUILD)
        await self.tree.sync(guild=DEV_GUILD)
        print("Commands synced")

    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message: discord.Message):
        if message.author == client.user:
            # do not do anything if the message is from myself
            return
        
        print(f'Message from {message.author}: {message.content}')
        # modify the below to see if its the command for setting the output channel

        # https://discordpy.readthedocs.io/en/stable/api.html#discord.Member
        # if message.content.startswith('$hello'):
        #     await message.channel.send('Hello!')
        
        # query server to see if this message, from this server, contains a word that a user wants to be mentioned for
    
    async def on_guild_join(self, guild: discord.Guild):
        # add this server to the database
        pass

    async def on_guild_remove(self, guild: discord.Guild):
        # remove server from database
        # wait do i actually need to do this?
        pass

intents = discord.Intents.default()
intents.message_content = True

client = Client(intents = intents)

load_dotenv()
apikey = os.getenv("key")

# logging file
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

client.run(apikey, log_handler=handler)