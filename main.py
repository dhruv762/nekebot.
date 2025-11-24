import discord
from discord.ext import commands
import json
import os

with open("config.json") as f:
    config = json.load(f)

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=config["prefix"], intents=intents)

@bot.event
async def setup_hook():
    for filename in os.listdir("./commands"):
        if filename.endswith(".py") and filename != "__init__.py":
            await bot.load_extension(f"commands.{filename[:-3]}")



@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("> **Command Not Found**")
    else:
        await ctx.send("> **An Error Occurred**")

bot.run(config["token"])
