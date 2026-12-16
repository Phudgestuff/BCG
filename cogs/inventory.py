import disnake
from disnake.ext import commands
from cogs._ids import user_exists
from db import db
from db.db import InventoryEntry
import cards.card_utils as cutil

class ViewCog(commands.Cog):
    def __init__(self, bot: commands.InteractionBot):
        self.bot = bot
        self.page_entries = 10

    @commands.slash_command(description="View your cards")
    async def view(self, ctx: disnake.ApplicationCommandInteraction):
        pass

    def get_cards_between_indicies(self, uid: int, start: int, end: int) -> tuple[bool, list[InventoryEntry]]:
        cards_list = db.get_user_cards(uid)
        amount_cards = len(cards_list)
        if amount_cards < end:
            r_end = len(cards_list)
        else:
            r_end = end
        return ((end >= amount_cards), cards_list[start:r_end])

    def format_card(self, card: InventoryEntry) -> str:
        card_id = card['id']
        rarity = card['rarity']
        amount = card['amount']
        card_type = cutil.get_card_type(card_id)
        if card_type == cutil.CardType.CHAR:
            info = cutil.get_char_info(card_id)
        else:
            info = cutil.get_ability_info(card_id)
        name = info['name']
        rarity_str = cutil.format_rarity(rarity)
        dnd = info['dnd']
        # IMPORTANT: Whitespaces here are not regular
        # We are using U+2800 (Braille pattern blank)
        if info['dnd'] is None:
            dnd_name = f""
        else:
            dnd_name = f"⠀•⠀*{dnd}*"
        if amount > 1:
            amount_str = f"⠀•⠀**{amount}x**"
        else:
            amount_str = ""
        return f"**{name}**⠀•⠀{rarity_str}{dnd_name}{amount_str}"

    def format_inventory_page(self, cards: list[InventoryEntry], start_i: int) -> disnake.Embed:
        cards_str_arr = []
        for i, card in enumerate(cards):
            cards_str_arr.append(f"`{i+1+start_i}`⠀{self.format_card(card)}")
        content = "\n".join(cards_str_arr)

        return disnake.Embed(
            title="Your inventory",
            colour=disnake.Colour.teal(),
            description=content
        ) 

    async def send_inventory_message(
            self,
            ctx: disnake.Interaction,
            content: disnake.Embed,
            *,
            user_id: int,
            prev_indicies: tuple[int, int]=(-1, -1),
            next_indicies: tuple[int, int]=(-1, -1),
            edit=True):
        if edit:
            send = ctx.response.edit_message
        else:
            send = ctx.response.send_message

        await send(
            embed=content,
            components=[
                disnake.ui.Button(
                    label="Previous",
                    style=disnake.ButtonStyle.primary,
                    custom_id=f"inv_prev:{user_id}:{prev_indicies[0]}:{prev_indicies[1]}",
                    disabled=(prev_indicies == (-1, -1))
                ),
                disnake.ui.Button(
                    label="Next",
                    style=disnake.ButtonStyle.primary,
                    custom_id=f"inv_next:{user_id}:{next_indicies[0]}:{next_indicies[1]}",
                    disabled=(next_indicies == (-1, -1))
                )
            ]
        )

    @view.sub_command(description="View all your cards")
    async def inventory(self, ctx: disnake.ApplicationCommandInteraction):
        uid = ctx.user.id
        if not user_exists(uid):
            await ctx.response.send_message("You have not joined BCG.", ephemeral=True)
            return

        last_page, cards_list = self.get_cards_between_indicies(uid, 0, self.page_entries)
        cards_display = self.format_inventory_page(cards_list, 0)
        if last_page:
            next_indicies = (-1, -1)
        else:
            next_indicies = (self.page_entries, self.page_entries*2)

        await self.send_inventory_message(
            ctx,
            cards_display,
            user_id=uid,
            edit=False,
            next_indicies=next_indicies
        )

    @commands.Cog.listener("on_button_click")
    async def inventory_button_listener(self, ctx: disnake.MessageInteraction):
        if ctx.component.custom_id is None:
            return

        id_parts = ctx.component.custom_id.split(":")
        # not the type we are looking for,
        # or there are no more inventory pages to show
        if id_parts[0] not in ["inv_prev", "inv_next"]:
            return

        # get indicies
        start_i = int(id_parts[2])
        end_i = int(id_parts[3])
        uid = int(id_parts[1])

        last_page, cards_list = self.get_cards_between_indicies(uid, start_i, end_i)
        cards_display = self.format_inventory_page(cards_list, start_i)

        # calculate next and previous indicies
        # set to (-1, -1) if they are out of range
        # if there exists a next page
        if not last_page:
            next_indicies = (end_i, end_i + self.page_entries)
        else:
            next_indicies = (-1, -1)

        # if there exists a previous page
        if start_i > 0:
            prev_indicies = (start_i - self.page_entries, start_i)
        else:
            prev_indicies = (-1, -1)

        await self.send_inventory_message(
            ctx,
            cards_display,
            user_id=uid,
            prev_indicies=prev_indicies,
            next_indicies=next_indicies
        )

def setup(bot: commands.InteractionBot):
    bot.add_cog(ViewCog(bot))