# https://discordpy.readthedocs.io/en/stable/api.html

import discord
import logging

from dotenv import load_dotenv
import os

# inherit from base discord client class
class Client(discord.Client):

    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message: discord.Message):
        if message.author == client.user:
            # do not do anything if the message is from myself
            return
        
        print(f'Message from {message.author}: {message.content}')
        # modify the below to see if its the command for setting the output channel

        # https://discordpy.readthedocs.io/en/stable/api.html#discord.Member
        if message.content.startswith('$hello'):
            await message.channel.send('Hello!')
        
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