import sys
if sys.version_info < (3, 14):
    sys.exit("Python 3.14 or newer is required to run this bot")
import json
from db.db import close_db_connection
from pathlib import Path
from disnake.ext import commands

bot = commands.InteractionBot()

with open("token.json", "r") as file:
    token = json.loads(file.read())['token']

for file in Path("cogs").glob("*.py"):
    if not file.name.startswith("_"):
        bot.load_extension(f"cogs.{file.stem}")

@bot.event
async def on_ready():
    print(f"logged in: {bot.user}")

try:
    bot.run(token)
finally:
    close_db_connection()