from cogs._ids import user_exists, add_id
from db import db
import disnake
from disnake.ext import commands

class UsersCog(commands.Cog):
    def __init__(self, bot: commands.InteractionBot):
        self.bot = bot

    @commands.slash_command(description="Adds your account to BCG")
    async def start(self, ctx: disnake.ApplicationCommandInteraction):
        uid = ctx.user.id
        if user_exists(uid):
            await ctx.response.send_message("You have already joined BCG", ephemeral=True)
            return

        db.create_user(uid)
        await ctx.response.send_message("Welcome to BCG!")
        add_id(uid)

def setup(bot: commands.InteractionBot):
    bot.add_cog(UsersCog(bot))
