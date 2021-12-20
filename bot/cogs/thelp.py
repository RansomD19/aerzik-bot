from typing import List, Tuple

import nextcord
from nextcord.ext import commands, menus
import json


class HelpPageSource(menus.ListPageSource):
    """Page source for dividing the list of tuples into pages and displaying them in embeds"""

    def __init__(self, help_command: "NewHelpCommand", data: List[Tuple[str, str]]):
        self._help_command = help_command
        # you can set here how many items to display per page
        # super().__init__(data, per_page=2)
        super().__init__(data, per_page=5)

    async def format_page(self, menu: menus.ButtonMenuPages, entries: List[Tuple[str, str]]):
        """
        Returns an embed containing the entries for the current page
        """
        prefix = self._help_command.context.clean_prefix
        invoked_with = self._help_command.invoked_with
        # create embed
        embed = nextcord.Embed(colour=0xCBB2FE)

        embed.description = (
            f'`{prefix}{invoked_with} <category_name>` for more info on a category\n'
            f'`{prefix}{invoked_with} <command_name>` for more info on a command\n'

        )

        # add the entries to the embed
        for entry in entries:
            na = "".join(entry[0])
            va = "".join(entry[1])
            embed.add_field(name=na,
                            value=va, inline=False)
        # set the footer to display the page number
        embed.set_footer(
            text=f'Page {menu.current_page + 1}/{self.get_max_pages()}')
        return embed


class HelpButtonMenuPages(menus.ButtonMenuPages):
    """Subclass of ButtonMenuPages to add an interaction_check"""

    def __init__(self, ctx: commands.Context, timeout=60, **kwargs):
        super().__init__(timeout=timeout, **kwargs)
        self._ctx = ctx

    async def interaction_check(self, interaction: nextcord.Interaction) -> bool:
        """Ensure that the user of the button is the one who called the help command"""
        return self._ctx.author == interaction.user


class NewHelpCommand(commands.MinimalHelpCommand):
    """Custom help command override using embeds and button pagination"""

    def get_command_signature(self, command: commands.core.Command):
        """Retrieves the signature portion of the help page."""
        return f"{self.context.clean_prefix}{command.qualified_name} {command.signature}"

    async def send_bot_help(self, mapping: dict):
        """implements bot command help page"""
        prefix = self.context.clean_prefix
        invoked_with = self.invoked_with
        embed = nextcord.Embed(title="Command List", colour=0xCBB2FE)
        embed.description = (
            f'`{prefix}{invoked_with} <category_name>` for more info on a category\n'
            f'`{prefix}{invoked_with} <command_name>` for more info on a command'
        )
        # Opening json file
        with open("json/change.json", "r") as f:
            data = json.load(f)
        # Getting Cog name
        names = []
        for cog, commands in mapping.items():
            name = cog.qualified_name.title() if cog is not None else ""
            names.append(name)
        cog_names = "\n".join(names)
        embed.add_field(name="Updates 🖥", value=f"{data}", inline=False)
        embed.add_field(
            name="Cogs ⚙", value=f"```{cog_names}```", inline=False)

        # TO SEND A MESSAGE
        await self.get_destination().send(embed=embed)

        # create a list of tuples for the page source
        # embed_fields = []
        # for cog, commands in mapping.items():
        #     # name = "No Category" if cog is None else cog.qualified_name.title()
        #     name = cog.qualified_name.title() if cog is not None else ''
        #     # To get commands
        #     filtered = await self.filter_commands(commands, sort=True)
        #     if filtered:
        #         # \u2002 = en space
        #         value = "\u2002".join(f"`{prefix}{c.name}`" for c in filtered)
        #         if cog and cog.description:
        #             value = f"{cog.description}\n{value}"
        #         # add (name, value) pair to the list of fields
        #         embed_fields.append((name, value))
        #     embed_fields.append(name)

        # create a pagination menu that paginates the fields
        # pages = HelpButtonMenuPages(
        #     ctx=self.context,
        #     source=HelpPageSource(self, embed_fields),
        #     disable_buttons_after=True
        # )
        # await pages.start(self.context)

    async def send_cog_help(self, cog: commands.Cog):
        """implements cog help page"""
        embed = nextcord.Embed(
            title=f"{cog.qualified_name.title()} Commands")
        if cog.description:
            embed.description = cog.description

        filtered = await self.filter_commands(cog.get_commands(), sort=True)
        embed_fields = []
        for command in filtered:
            name = f"**{self.get_command_signature(command)}**",
            value = f"```{command.short_doc}```" or "```No desc provided```",
            embed_fields.append((name, value))

        # embed.set_footer(
        #     text=f"Use {self.context.clean_prefix}help [command] for more info on a command."
        # )
        # TO SEND A MESSAGE
        # await self.get_destination().send(embed=embed)
        # TO SEND PAGINATION
        pages = HelpButtonMenuPages(
            ctx=self.context,
            source=HelpPageSource(self, embed_fields),
            disable_buttons_after=True
        )
        await pages.start(self.context)

    async def send_group_help(self, group: commands.Group):
        """implements group help page and command help page"""
        embed = nextcord.Embed(
            title=group.qualified_name.title(), colour=0xCBB2FE)
        if group.help:
            embed.description = group.help

        if isinstance(group, commands.Group):
            filtered = await self.filter_commands(group.commands, sort=True)
            for command in filtered:
                embed.add_field(
                    name=f"**{self.get_command_signature(command)}**",
                    value=f"```{command.short_doc}```" or "```No desc provided```",
                    inline=False,
                )

        await self.get_destination().send(embed=embed)

    # Use the same function as group help for command help
    async def send_command_help(self, group: commands.Group):
        embed = nextcord.Embed(title=group.qualified_name, colour=0xCBB2FE)
        if group.help:
            embed.description = group.help

        if isinstance(group, commands.Group):
            filtered = await self.filter_commands(group.commands, sort=True)
            for command in filtered:
                embed.add_field(
                    name=f"**{self.get_command_signature(command)}**",
                    value=f"```{command.short_doc}```" or "```No desc provided```",
                    inline=False,
                )

        await self.get_destination().send(embed=embed)


class HelpCog(commands.Cog, name="Help"):
    """Displays help information for commands and cogs"""

    def __init__(self, bot: commands.Bot):
        self.__bot = bot
        self.__original_help_command = bot.help_command
        bot.help_command = NewHelpCommand()
        bot.help_command.cog = self

    def cog_unload(self):
        self.__bot.help_command = self.__original_help_command


def setup(bot: commands.Bot):
    bot.add_cog(HelpCog(bot))
