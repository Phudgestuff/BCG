from cogs._ids import user_exists
from db import db
from cards import card_utils as cutil
from cards.card_info import Rarity
import disnake
from disnake.ext import commands

class PacksCog(commands.Cog):
    def __init__(self, bot: commands.InteractionBot):
        self.bot = bot

    @commands.slash_command(description="View your packs")
    async def packs(self, ctx: disnake.ApplicationCommandInteraction):
        uid = ctx.user.id
        if not user_exists(uid):
            await ctx.response.send_message("You have not joined BCG.", ephemeral=True)
            return

        packs_amount = db.get_amount_packs(uid)
        await ctx.response.send_message(
            f"You have {packs_amount} pack{'s' if packs_amount != 1 else ''} ready to open. Open one with `/open`.")

    def format_cards_section(
            self, rarity: Rarity, cards: list[str]) -> str:
        # format so rarity is the name of the list
        # and then the items are listed in bullet points below
        return '\n- '.join(
            [cutil.format_rarity(rarity) + ":"] + cards) + "\n"

    def format_cards_dict(
            self,
            cards_dict: dict[Rarity, list[str]]
            ) -> str:
        card_display = []
        for (key, val) in cards_dict.items():
            if len(val) != 0:
                card_display.append(self.format_cards_section(key,val))
        return "\n".join(card_display)

    def format_cards(self,
                     cards: list[tuple[str, cutil.Rarity]]) -> str:
        cards_dict: dict[Rarity, list[str]] = {
            Rarity.COMMON: [],
            Rarity.UNCOMMON: [],
            Rarity.RARE: [],
            Rarity.ULTRA_RARE: [],
            Rarity.LEGENDARY: [],
            Rarity.MYTHIC: []
        }
        for card in cards:
            id = card[0]
            # format the rarity name
            rarity = card[1]
            type = cutil.get_card_type(id)
            
            if type == cutil.CardType.CHAR:
                #type_name = "Character"
                info = cutil.get_char_info(id)
                name = info['name']
                dnd_name = f"*({info['dnd']})*"
            else:
                #type_name = "Ability"
                info = cutil.get_ability_info(id)
                name = info['name']
                dnd = info['dnd']
                if dnd is None:
                    dnd_name = ""
                else:
                    dnd_name = f"*({dnd})*"
            formatted_card = f"**{name}** {dnd_name}"
            cards_dict[rarity].append(formatted_card)

        return self.format_cards_dict(cards_dict)

    @commands.slash_command(description="Open a pack")
    async def open(self, ctx: disnake.ApplicationCommandInteraction):
        uid = ctx.user.id
        if not user_exists(uid):
            await ctx.response.send_message("You have not joined BCG.", ephemeral=True)
            return

        if db.get_amount_packs(uid) < 1:
            await ctx.response.send_message("You do not have any packs to open.", ephemeral=True)
            return

        cards = cutil.gen_pack(card_amount=5)
        for (card, rarity) in cards:
            db.grant_card(uid, card, rarity)
        db.consume_pack(uid)

        formatted_cards = self.format_cards(cards)
        embed = disnake.Embed(
            title="Pack Opening",
            colour=disnake.Colour.teal(),
            description=formatted_cards
        )
        await ctx.response.send_message(embed=embed)

def setup(bot: commands.InteractionBot):
    bot.add_cog(PacksCog(bot))