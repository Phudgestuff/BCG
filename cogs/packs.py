from cogs._ids import user_exists
from db import db
import disnake
from disnake.ext import commands

pack = commands.SubCommandGroup(name="pack")

class PacksCog(commands.Cog):
    def __init__(self, bot: commands.InteractionBot):
        self.bot = bot

    @pack.sub_command(description="View your packs")
    async def view(self, ctx: disnake.ApplicationCommandInteraction):
        uid = ctx.user.id
        if not user_exists(uid):
            await ctx.response.send_message("You have not joined BCG.", ephemeral=True)
            return

        packs_amount = db.get_amount_packs(uid)
        await ctx.response.send_message(f"You have {packs_amount} packs ready to open.")


def setup(bot: commands.InteractionBot):
    bot.add_cog(PacksCog(bot))