from cogs._ids import user_exists
from db import db
import disnake
from disnake.ext import commands

class MessagesCog(commands.Cog):
    def __init__(self, bot: commands.InteractionBot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message: disnake.Message):
        if message.author.bot or not user_exists(message.author.id):
            return
        uid = message.author.id
        gets_pack = db.incr_user_msgs(uid)
        if gets_pack:
            await message.reply("You have earned a new card pack! View your packs with `/pack view`.")
            db.give_pack(uid)

def setup(bot: commands.InteractionBot):
    bot.add_cog(MessagesCog(bot))