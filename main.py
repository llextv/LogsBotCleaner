import discord
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()
intents = discord.Intents.default()
intents.message_content = True
TOKEN = os.getenv("DISCORD_TOKEN")

bot = commands.Bot(command_prefix='>>', intents=intents)

@bot.event
async def on_ready():
  print(f'Bot connecté en tant que {bot.user}')

async def main():
  async with bot:
    await bot.load_extension("commands.moderation")
    await bot.load_extension("commands.webhook")
    await bot.start(TOKEN)

asyncio.run(main())
