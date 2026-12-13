import json
import disnake
from disnake.ext import commands

bot = commands.InteractionBot()

with open("token.json", "r") as file:
    token = json.loads(file.read())['token']

@bot.event
async def on_ready():
    print(f"logged in: {bot.user}")

bot.run(token)